#!/usr/bin/env node
/**
 * gen_deck_thumbs.mjs — 複数ファイルの deck の各ページのサムネイルを生成する（deck_index.html の「無限ギャラリー」一覧用）。
 *
 * 背景：deck_index.html には 2 種類の一覧がある——
 *   · グリッド grid（既定 60%）：iframe で実際の子ページをレンダリング。鮮明で見たままなので、サムネイルは要らない。
 *   · 無限ギャラリー gallery（40%）：全ページを継ぎ目なく無限に敷き詰めてゆっくり漂わせる。数十〜百を超えるタイルをすべて iframe にすると重くなるので、
 *     ギャラリーは <img> のサムネイルを使う——同じ画像を何度使ってもブラウザのデコードは 1 回で済み、滑らかに動く。
 *   このスクリプトはギャラリー用のサムネイルを用意する。grid モードには不要。
 *
 * 使い方（deck プロジェクトのルートにコピーし、依存を入れてから実行）：
 *   npm install playwright sharp     （sharp は任意：なければブラウザがサムネイルの大きさで直接 JPEG を撮る）
 *   node gen_deck_thumbs.mjs --slides slides --out thumbs [--width 1600] [--quality 86]
 *
 * そのうえで index.html の MANIFEST の各項目に thumb を加える（file と同名の .jpg）：
 *   { file: "slides/01-cover.html", thumb: "thumbs/01-cover.jpg", label: "表紙" }
 * deck_index.html はギャラリーモードでだけ thumb を使い、グリッドモードは常に file(iframe) を使う。thumb がなければギャラリーは iframe に戻る。
 *
 * ヒント：サムネイルの解像度を下げすぎない（既定 1600px）。低いとギャラリーでカードを hover して拡大したときにぼやける。
 */
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

const arg = (n, d) => { const i = process.argv.indexOf('--' + n); return i > -1 && process.argv[i + 1] ? process.argv[i + 1] : d; };
const slidesDir = arg('slides', 'slides');
const outDir = arg('out', 'thumbs');
const width = parseInt(arg('width', '1600'), 10);
const quality = parseInt(arg('quality', '86'), 10);
const W = parseInt(arg('canvas-w', '1920'), 10);
const H = parseInt(arg('canvas-h', '1080'), 10);

if (!fs.existsSync(slidesDir)) { console.error('slides ディレクトリが見つからない: ' + slidesDir); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });
const files = fs.readdirSync(slidesDir).filter(f => f.endsWith('.html')).sort();
if (!files.length) { console.error('slides ディレクトリに .html がない'); process.exit(1); }

const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' })).catch(() => chromium.launch({ channel: 'msedge' }));  // Playwright のブラウザをダウンロードしていなければ、ユーザーがインストール済みの Chrome / Edge を借りる
const sharp = await import('sharp').then(m => m.default).catch(() => null);
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: sharp ? 1 : width / W });
let ok = 0;
for (const f of files) {
  const base = f.replace(/\.html$/, '');
  const out = path.join(outDir, base + '.jpg');
  try {
    await page.goto('file://' + path.resolve(slidesDir, f), { waitUntil: 'load' });
    await page.waitForTimeout(2800);                 // webfont / 画像の paint を待つ
    if (sharp) {
      const buf = await page.screenshot({ type: 'png', clip: { x: 0, y: 0, width: W, height: H } });
      await sharp(buf).resize(width).jpeg({ quality }).toFile(out);
    } else {
      await page.screenshot({ path: out, type: 'jpeg', quality, clip: { x: 0, y: 0, width: W, height: H } });
    }
    ok++; console.log('[ok] ' + out);
  } catch (e) { console.error('[FAIL] ' + f + ': ' + e.message); }
}
await browser.close();
console.log(`\n=== ${ok}/${files.length} 枚のサムネイル → ${outDir}/ ===`);
console.log('index.html の MANIFEST の各項目に thumb: "' + outDir + '/<同名>.jpg" を加える（ギャラリーモードでだけ使う）');
