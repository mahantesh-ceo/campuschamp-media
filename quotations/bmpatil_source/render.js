const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , input, output, company] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: output, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: `<div style="width:100%;font-family:Inter,sans-serif;font-size:7px;color:#5b6776;padding:0 13mm;display:flex;justify-content:space-between;">
      <span>${company} · Robotics, AI & Data Science Lab Proposal · Confidential</span>
      <span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`,
  });
  await browser.close();
})();
