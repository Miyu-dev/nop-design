#!/usr/bin/env node
/**
 * narrate-pipeline.mjs · 長いナレーションのタイムラインを作る
 *
 * 入力：Markdown のナレーション原稿（## scene-id で段落分け、[[cue:id]] で要所に印）
 *      ＋ユーザーが用意した音声ファイル（自分の録音、または好きな音声合成サービスで作ったもの）
 * 出力：voiceover.mp3（全段をつないだ音声）＋ timeline.json（各段の start/end と cue の絶対時刻）
 *
 * nop-design は音声合成サービスを同梱しない。外部への送信は一切ない。
 *
 * 使い方：
 *   node scripts/narrate-pipeline.mjs --script demo.md --audio-dir voice/ --out-dir _narration_demo
 *
 * 音声ファイルの置き方（--audio-dir の中。拡張子は mp3 / wav / m4a）：
 *   段ごと：   <scene-id>.mp3                 cue の時刻は文字数の比率で推定する
 *   区切りごと：<scene-id>-1.mp3, <scene-id>-2.mp3 …   原稿を [[cue:…]] で区切った順に 1 から。
 *              段のすべての区切りがそろっていれば実測し、cue の時刻が正確になる
 *
 * 原稿の形式：
 *   ---
 *   title: LLM とは
 *   gap: 0.3             # 段の間の無音（秒）。既定 0.3
 *   ---
 *
 *   ## intro
 *   こんにちは。5 分で LLM が何かを説明します。
 *
 *   ## what-is
 *   LLM は Large Language Model の略で、[[cue:bigmodel]]数千億のパラメータを持つニューラルネットワークです。
 *
 * 出力（out-dir の中）：
 *   audio/<scene-id>.mp3  段ごとの音声（24kHz モノラル mp3 に変換済み）
 *   voiceover.mp3         全段をつないだ音声
 *   timeline.json         スキーマは references/voiceover-pipeline.md
 *
 * 依存：ffmpeg、ffprobe
 */

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const AUDIO_EXTS = ['.mp3', '.wav', '.m4a'];

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--script') args.script = argv[++i];
    else if (a === '--out-dir') args.outDir = argv[++i];
    else if (a === '--audio-dir') args.audioDir = argv[++i];
    else if (a === '--help' || a === '-h') args.help = true;
  }
  return args;
}

function usage() {
  console.error(`
narrate-pipeline.mjs · ナレーションのタイムラインを作る

  --script <path>      ナレーション原稿 .md（必須）
  --audio-dir <path>   ユーザーが用意した音声ファイルのディレクトリ（必須）
  --out-dir <path>     出力ディレクトリ（必須）

出力：<out-dir>/voiceover.mp3 + <out-dir>/timeline.json
`.trim());
  process.exit(1);
}

/**
 * Parse frontmatter + scene blocks from markdown
 * Returns { meta, scenes: [{ id, raw }] }
 */
function parseScript(md) {
  const meta = {};
  let body = md;
  const fmMatch = md.match(/^---\n([\s\S]*?)\n---\n/);
  if (fmMatch) {
    for (const line of fmMatch[1].split('\n')) {
      const idx = line.indexOf(':');
      if (idx < 0) continue;
      const key = line.slice(0, idx).trim();
      const val = line.slice(idx + 1).trim();
      meta[key] = val;
    }
    body = md.slice(fmMatch[0].length);
  }
  const scenes = [];
  const re = /^##\s+([\w-]+)\s*\n([\s\S]*?)(?=^##\s+[\w-]+\s*\n|$(?![\r\n]))/gm;
  let m;
  while ((m = re.exec(body)) !== null) {
    scenes.push({ id: m[1], raw: m[2].trim() });
  }
  return { meta, scenes };
}

/**
 * Split a scene's text by [[cue:id]] markers into chunks.
 * Returns: { chunks: [{ text, cueAfter? }] }
 *   cueAfter is the cue id that follows this chunk (chunk's end = cue position)
 *
 * Example: "A[[cue:x]]B[[cue:y]]C" =>
 *   chunks: [
 *     { text: "A", cueAfter: "x" },
 *     { text: "B", cueAfter: "y" },
 *     { text: "C" }
 *   ]
 */
function splitByCues(text) {
  const chunks = [];
  const re = /\[\[cue:([\w-]+)\]\]/g;
  let lastIdx = 0;
  let m;
  while ((m = re.exec(text)) !== null) {
    const before = text.slice(lastIdx, m.index).trim();
    chunks.push({ text: before, cueAfter: m[1] });
    lastIdx = m.index + m[0].length;
  }
  const tail = text.slice(lastIdx).trim();
  chunks.push({ text: tail });
  // 空のテキストブロックを除く（cue が段の先頭/末尾にくっついているとき）
  return chunks.filter((c) => c.text.length > 0 || c.cueAfter);
}

function getDuration(filePath) {
  const out = execFileSync('ffprobe', [
    '-v', 'error',
    '-show_entries', 'format=duration',
    '-of', 'default=noprint_wrappers=1:nokey=1',
    filePath,
  ], { encoding: 'utf8' });
  return parseFloat(out.trim());
}

function findAudio(dir, base) {
  for (const ext of AUDIO_EXTS) {
    const p = path.join(dir, base + ext);
    if (fs.existsSync(p)) return p;
  }
  return null;
}

// どんな形式の入力も 24kHz モノラル mp3 にそろえる（concat の -c copy と無音ファイルに合わせる）
function normalize(input, output) {
  execFileSync(
    'ffmpeg',
    ['-y', '-i', input, '-ar', '24000', '-ac', '1', '-acodec', 'libmp3lame', '-q:a', '4', output],
    { stdio: ['ignore', 'pipe', 'pipe'] },
  );
}

function ffmpegConcat(inputs, output) {
  // concat demuxer で同じエンコードの mp3 をつなぐ
  const listFile = output + '.list';
  fs.writeFileSync(
    listFile,
    inputs.map((p) => `file '${p.replace(/'/g, "'\\''")}'`).join('\n'),
  );
  execFileSync(
    'ffmpeg',
    ['-y', '-f', 'concat', '-safe', '0', '-i', listFile, '-c', 'copy', output],
    { stdio: ['ignore', 'pipe', 'pipe'] },
  );
  fs.unlinkSync(listFile);
}

function makeSilence(duration, outPath) {
  execFileSync(
    'ffmpeg',
    ['-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', String(duration),
     '-q:a', '9', '-acodec', 'libmp3lame', outPath],
    { stdio: ['ignore', 'pipe', 'pipe'] },
  );
}

async function main() {
  const args = parseArgs(process.argv);
  if (args.help || !args.script || !args.outDir) usage();

  if (!args.audioDir) usage();
  const srcDir = path.resolve(args.audioDir);
  if (!fs.existsSync(srcDir)) {
    console.error(`エラー：--audio-dir が存在しない：${srcDir}`);
    process.exit(1);
  }

  const scriptPath = path.resolve(args.script);
  const outDir = path.resolve(args.outDir);
  const audioDir = path.join(outDir, 'audio');
  
  fs.mkdirSync(audioDir, { recursive: true });
  // 最後に丸ごと削除するので、既存のフォルダと重ならない名前を毎回作る
  const tmpDir = fs.mkdtempSync(path.join(outDir, '.tmp-'));

  const md = fs.readFileSync(scriptPath, 'utf8');
  const { meta, scenes } = parseScript(md);
  if (scenes.length === 0) {
    console.error('エラー：ナレーション原稿に ## scene の段がない。少なくとも 1 段必要。');
    process.exit(1);
  }

  const gap = meta.gap ? parseFloat(meta.gap) : 0.3;

  // 先に全段の音声がそろっているか確かめる（途中まで処理してから止まらない）
  const plan = scenes.map((scene) => {
    const chunks = splitByCues(scene.raw);
    const spoken = chunks.filter((c) => c.text);
    const parts = spoken.map((_, k) => findAudio(srcDir, `${scene.id}-${k + 1}`));
    if (spoken.length > 0 && parts.every(Boolean)) return { scene, chunks, mode: 'parts', parts };
    const whole = findAudio(srcDir, scene.id);
    return { scene, chunks, mode: whole ? 'whole' : 'missing', whole };
  });
  const missing = plan.filter((p) => p.mode === 'missing').map((p) => p.scene.id);
  if (missing.length) {
    console.error(`エラー：音声ファイルがない段：${missing.join(', ')}（${srcDir} に <scene-id>.mp3 / .wav / .m4a を置く）`);
    process.exit(1);
  }

  console.error(`[narrate] script=${path.basename(scriptPath)} scenes=${scenes.length} audio-dir=${srcDir} gap=${gap}s`);

  // 段の間の無音ファイル（1 つを共用）
  const gapFile = path.join(tmpDir, 'gap.mp3');
  if (gap > 0) makeSilence(gap, gapFile);

  const timeline = {
    title: meta.title || path.basename(scriptPath, '.md'),
    gap,
    totalDuration: 0,
    scenes: [],
  };

  let cursor = 0;
  const sceneAudioFiles = [];

  for (let i = 0; i < plan.length; i++) {
    const { scene, chunks, mode } = plan[i];
    console.error(`[narrate] (${i + 1}/${plan.length}) scene="${scene.id}" (${mode === 'parts' ? '区切りごとの音声・実測' : '段の音声・cue は文字数比で推定'})`);

    const sceneAudio = path.join(audioDir, `${scene.id}.mp3`);
    const chunkRecords = []; // 各区切りの段内 start/end（字幕用）
    const cueRecords = [];

    if (mode === 'parts') {
      const files = plan[i].parts.map((src, k) => {
        const out = path.join(tmpDir, `${scene.id}-${k + 1}.mp3`);
        normalize(src, out);
        return out;
      });
      let c = 0, k = 0;
      for (const chunk of chunks) {
        if (chunk.text) {
          const d = getDuration(files[k++]);
          chunkRecords.push({ text: chunk.text, start: c, end: c + d });
          c += d;
        }
        if (chunk.cueAfter) cueRecords.push({ id: chunk.cueAfter, offset: c });
      }
      if (files.length === 1) fs.copyFileSync(files[0], sceneAudio);
      else ffmpegConcat(files, sceneAudio);
    } else {
      normalize(plan[i].whole, sceneAudio);
      const total = getDuration(sceneAudio);
      const chars = chunks.reduce((n, ch) => n + ch.text.length, 0) || 1;
      let c = 0;
      for (const chunk of chunks) {
        const d = total * chunk.text.length / chars;
        if (chunk.text) chunkRecords.push({ text: chunk.text, start: c, end: c + d });
        c += d;
        if (chunk.cueAfter) cueRecords.push({ id: chunk.cueAfter, offset: c });
      }
    }
    for (const r of chunkRecords) console.error(`  ${r.start.toFixed(2)}–${r.end.toFixed(2)}s · ${r.text.slice(0, 30)}${r.text.length > 30 ? '…' : ''}`);

    const sceneDuration = getDuration(sceneAudio);

    // 全体のトラックにつなぐ：先に gap（最初の段以外）、次に scene
    if (i > 0 && gap > 0) {
      sceneAudioFiles.push(gapFile);
      cursor += gap;
    }
    sceneAudioFiles.push(sceneAudio);

    timeline.scenes.push({
      id: scene.id,
      start: cursor,
      end: cursor + sceneDuration,
      duration: sceneDuration,
      audio: path.relative(outDir, sceneAudio),
      text: scene.raw.replace(/\[\[cue:[\w-]+\]\]/g, ''),
      // chunks: 字幕を 1 文ずつ表示するために使う。start/end は段内の相対時間、absoluteStart/absoluteEnd はトラック全体での絶対時間
      // words: 字単位のタイムスタンプ（カラオケ字幕用）。ユーザー提供の音声からは得られないので常に空配列
      chunks: chunkRecords.map((c) => ({
        text: c.text,
        start: c.start,
        end: c.end,
        absoluteStart: cursor + c.start,
        absoluteEnd: cursor + c.end,
        words: [],
      })),
      cues: cueRecords.map((c) => ({
        id: c.id,
        offset: c.offset,
        absoluteTime: cursor + c.offset,
      })),
    });

    cursor += sceneDuration;
  }

  // トラック全体をつなぐ
  const voiceoverPath = path.join(outDir, 'voiceover.mp3');
  ffmpegConcat(sceneAudioFiles, voiceoverPath);
  timeline.totalDuration = getDuration(voiceoverPath);
  timeline.voiceover = 'voiceover.mp3';

  fs.writeFileSync(
    path.join(outDir, 'timeline.json'),
    JSON.stringify(timeline, null, 2),
  );

  // tmp を片付ける
  fs.rmSync(tmpDir, { recursive: true, force: true });

  console.error(`\n[narrate] 完了。`);
  console.error(`  voiceover: ${voiceoverPath}`);
  console.error(`  timeline:  ${path.join(outDir, 'timeline.json')}`);
  console.error(`  総時間:    ${timeline.totalDuration.toFixed(2)}s (${(timeline.totalDuration / 60).toFixed(2)} min)`);
  console.error(`  段数:      ${timeline.scenes.length}`);
  const totalCues = timeline.scenes.reduce((sum, s) => sum + s.cues.length, 0);
  console.error(`  cue 数:    ${totalCues}`);
}

main().catch((err) => {
  console.error(`narrate-pipeline 失敗：${err.message}`);
  console.error(err.stack);
  process.exit(1);
});
