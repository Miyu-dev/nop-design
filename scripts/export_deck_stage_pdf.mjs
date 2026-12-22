#!/usr/bin/env node
/**
 * export_deck_stage_pdf.mjs — 単一ファイルの <deck-stage> 構成専用の PDF 書き出し
 *
 * 使い方：
 *   node export_deck_stage_pdf.mjs --html <deck.html> --out <file.pdf> [--width 1920] [--height 1080]
 *
 * いつこのスクリプトを使うか？
 *   - deck が**単一の HTML ファイル**で、すべての slide が `<section>`、外側を `<deck-stage>` で包んでいる
 *   - このとき `export_deck_pdf.mjs`（複数ファイル専用）は使えない
 *
 * なぜ `page.pdf()` を直接使えないか（2026-04-20 にはまった記録）：
 *   1. deck-stage の shadow CSS `::slotted(section) { display: none }` により active な slide しか見えない
 *   2. print メディアでは外側の `!important` が shadow DOM のルールに勝てない
 *   3. 結果：PDF は常に 1 ページだけ（active な 1 枚）
 *
 * 解決策：
 *   HTML を開いた後、page.evaluate ですべての section を deck-stage の slot から抜き出し、
 *   body 直下の普通の div に付け替え、インライン style で position:relative + 固定サイズを強制し、
 *   各 section に page-break-after: always を付け、最後の 1 枚だけ auto にして末尾の白紙ページを防ぐ。
 *
 * 依存：playwright
 *   npm install playwright
 *
 * 出力の特徴：
 *   - 文字はベクターのまま（コピー可能、検索可能）
 *   - 見た目は 1:1 で忠実
 *   - フォントは Chromium が読み込めるものであること（ローカルフォントまたは Google Fonts）
 */

import { chromium } from 'playwright';
import fs from 'fs/promises';
import path from 'path';

function parseArgs() {
  const args = { width: 1920, height: 1080 };
  const a = process.argv.slice(2);
  for (let i = 0; i < a.length; i += 2) {
    const k = a[i].replace(/^--/, '');
    args[k] = a[i + 1];
  }
  if (!args.html || !args.out) {
    console.error('使い方: node export_deck_stage_pdf.mjs --html <deck.html> --out <file.pdf> [--width 1920] [--height 1080]');
    process.exit(1);
  }
  args.width = parseInt(args.width);
  args.height = parseInt(args.height);
  return args;
}

async function main() {
  const { html, out, width, height } = parseArgs();
  const htmlAbs = path.resolve(html);
  const outFile = path.resolve(out);

  await fs.access(htmlAbs).catch(() => {
    console.error(`HTML file not found: ${htmlAbs}`);
    process.exit(1);
  });

  console.log(`Rendering ${path.basename(htmlAbs)} → ${path.basename(outFile)}`);

  const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' })).catch(() => chromium.launch({ channel: 'msedge' }));  // Playwright のブラウザをダウンロードしていなければ、ユーザーがインストール済みの Chrome / Edge を借りる
  const ctx = await browser.newContext({ viewport: { width, height } });
  const page = await ctx.newPage();

  await page.goto('file://' + htmlAbs, { waitUntil: 'networkidle' });
  await page.waitForTimeout(2500);  // Google Fonts + deck-stage の初期化を待つ

  // 核心の修正：section を shadow DOM の slot から抜き出して平らにする
  const sectionCount = await page.evaluate(({ W, H }) => {
    const stage = document.querySelector('deck-stage');
    if (!stage) throw new Error('<deck-stage> not found — このスクリプトは単一ファイルの deck-stage 構成専用');
    const sections = Array.from(stage.querySelectorAll(':scope > section'));
    if (!sections.length) throw new Error('No <section> found inside <deck-stage>');

    // 印刷用スタイルを注入
    const style = document.createElement('style');
    style.textContent = `
      @page { size: ${W}px ${H}px; margin: 0; }
      html, body { margin: 0 !important; padding: 0 !important; background: #fff; }
      deck-stage { display: none !important; }
    `;
    document.head.appendChild(style);

    // body 直下に平らに並べる
    const container = document.createElement('div');
    container.id = 'print-container';
    sections.forEach(s => {
      // インライン style で最優先にする。position:relative で absolute の子要素を正しく収める
      s.style.cssText = `
        width: ${W}px !important;
        height: ${H}px !important;
        display: block !important;
        position: relative !important;
        overflow: hidden !important;
        page-break-after: always !important;
        break-after: page !important;
        margin: 0 !important;
        padding: 0 !important;
      `;
      container.appendChild(s);
    });
    // 最後のページは改ページしない。末尾の白紙ページを防ぐ
    const last = sections[sections.length - 1];
    last.style.pageBreakAfter = 'auto';
    last.style.breakAfter = 'auto';
    document.body.appendChild(container);
    return sections.length;
  }, { W: width, H: height });

  await page.waitForTimeout(800);

  await page.pdf({
    path: outFile,
    width: `${width}px`,
    height: `${height}px`,
    printBackground: true,
    preferCSSPageSize: true,
  });

  await browser.close();

  const stat = await fs.stat(outFile);
  const kb = (stat.size / 1024).toFixed(0);
  console.log(`\n✓ Wrote ${outFile}  (${kb} KB, ${sectionCount} pages, vector)`);
  console.log(`  ページ数の確認：mdimport "${outFile}" && pdfinfo "${outFile}" | grep Pages`);
}

main().catch(e => { console.error(e); process.exit(1); });
