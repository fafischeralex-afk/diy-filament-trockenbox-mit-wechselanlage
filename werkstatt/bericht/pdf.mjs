import { createRequire } from 'node:module'; import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [src, out, foot = 'Filamentschrank, Zwischenstand'] = process.argv.slice(2); const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://' + path.resolve(src)); await p.evaluate(() => document.fonts.ready);
await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, tagged: true, outline: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font:7.5pt sans-serif;color:#6b6f73;width:100%;padding:0 17mm;display:flex;justify-content:space-between"><span>' + foot + '</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>' });
await b.close();
