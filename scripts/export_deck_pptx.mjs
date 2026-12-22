#!/usr/bin/env node
/**
 * export_deck_pptx.mjs — 複数ファイルの slide deck を編集可能な PPTX に書き出す
 *
 * 使い方：
 *   node export_deck_pptx.mjs --slides <dir> --out <file.pptx>
 *
 * 振る舞い：
 *   - scripts/html2pptx.js を呼び、HTML DOM を要素ごとに PowerPoint のネイティブオブジェクトに変換する
 *   - 文字は本物のテキストボックスで、PPT 上でダブルクリックすればそのまま編集できる
 *   - body のサイズは 960pt × 540pt（LAYOUT_WIDE、13.333″ × 7.5″）
 *
 * ⚠️ HTML は 4 つの厳格な制約を満たすこと（references/editable-pptx.md を参照）：
 *   1. 文字は <p>/<h1>-<h6> で包む（div に直接文字を置かない）
 *   2. CSS グラデーションを使わない
 *   3. <p>/<h*> に background/border/shadow を付けない（外側の div に付ける）
 *   4. div に background-image を使わない（<img> を使う）
 *
 * 見た目優先で書いた HTML はほぼ通らない —— HTML の 1 行目から制約に沿って書く必要がある。
 * 見た目の自由度を優先する場面（アニメーション、web component、CSS グラデーション、複雑な SVG）では
 * export_deck_pdf.mjs / export_deck_stage_pdf.mjs で PDF に書き出す。
 *
 * 依存：npm install playwright pptxgenjs sharp
 *
 * ファイル名順に並べる（01-xxx.html → 02-xxx.html → ...）。
 */

import pptxgen from 'pptxgenjs';
import fs from 'fs/promises';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

function parseArgs() {
  const args = {};
  const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) {
    const k = a[i].replace(/^--/, '');
    args[k] = a[i + 1];
  }
  if (!args.slides || !args.out) {
    console.error('使い方: node export_deck_pptx.mjs --slides <dir> --out <file.pptx>');
    console.error('');
    console.error('⚠️ HTML は 4 つの厳格な制約を満たすこと（references/editable-pptx.md を参照）。');
    console.error('   見た目の自由度を優先する場面では export_deck_pdf.mjs で PDF に書き出す。');
    process.exit(1);
  }
  return args;
}

async function main() {
  const { slides, out } = parseArgs();
  const slidesDir = path.resolve(slides);
  const outFile = path.resolve(out);

  const files = (await fs.readdir(slidesDir))
    .filter(f => f.endsWith('.html'))
    .sort();
  if (!files.length) {
    console.error(`No .html files found in ${slidesDir}`);
    process.exit(1);
  }

  console.log(`Converting ${files.length} slides via html2pptx...`);

  const { createRequire } = await import('module');
  const require = createRequire(import.meta.url);
  let html2pptx;
  try {
    html2pptx = require(path.join(__dirname, 'html2pptx.js'));
  } catch (e) {
    console.error(`✗ html2pptx.js の読み込みに失敗：${e.message}`);
    console.error(`  依存が足りない場合は次を実行：npm install playwright pptxgenjs sharp`);
    process.exit(1);
  }

  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';  // 13.333 × 7.5 inch。HTML の body 960 × 540 pt に対応

  const errors = [];
  for (let i = 0; i < files.length; i++) {
    const f = files[i];
    const fullPath = path.join(slidesDir, f);
    try {
      await html2pptx(fullPath, pres);
      console.log(`  [${i + 1}/${files.length}] ${f} ✓`);
    } catch (e) {
      console.error(`  [${i + 1}/${files.length}] ${f} ✗  ${e.message}`);
      errors.push({ file: f, error: e.message });
    }
  }

  if (errors.length) {
    console.error(`\n⚠️ ${errors.length} 枚の slide の変換に失敗。よくある原因：HTML が 4 つの厳格な制約を満たしていない。`);
    console.error(`  詳しくは references/editable-pptx.md の「よくあるエラー早見表」を参照。`);
    if (errors.length === files.length) {
      console.error(`✗ すべて失敗したので PPTX は生成しない。`);
      process.exit(1);
    }
  }

  await pres.writeFile({ fileName: outFile });
  console.log(`\n✓ Wrote ${outFile}  (${files.length - errors.length}/${files.length} slides, 編集可能な PPTX)`);
}

main().catch(e => { console.error(e); process.exit(1); });
