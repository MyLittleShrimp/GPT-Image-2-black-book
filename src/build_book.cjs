const fs = require("node:fs");
const path = require("node:path");

const { chromium } = require("C:\\Users\\aaa\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\node\\node_modules\\playwright");

const root = path.resolve(__dirname, "..");
const srcPath = path.join(root, "src", "book.md");
const mdOutput = path.join(root, "GPT-Image-2-黑皮书.md");
const htmlOutput = path.join(root, "GPT-Image-2-黑皮书.html");
const pdfOutput = path.join(root, "GPT-Image-2-黑皮书.pdf");

const markdown = fs.readFileSync(srcPath, "utf8");
fs.writeFileSync(mdOutput, markdown, "utf8");

(async () => {
  const markedModule = await import("file:///C:/Users/aaa/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/marked/lib/marked.esm.js");
  const marked = markedModule.marked || markedModule.default || markedModule;
  const body = marked.parse(markdown, { gfm: true, breaks: false });

  const html = `<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GPT Image 2 黑皮书</title>
  <style>
    :root {
      --bg: #f3efe5;
      --ink: #151515;
      --muted: #5f5644;
      --line: #d6c7a4;
      --gold: #8a6a2f;
      --paper: #fffaf0;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      color: var(--ink);
      background: var(--bg);
      font-family: "Noto Serif SC","Songti SC","SimSun","Times New Roman",serif;
      line-height: 1.8;
    }
    .wrap {
      max-width: 860px;
      margin: 0 auto;
      padding: 56px 56px 96px;
      background: var(--paper);
      min-height: 100vh;
      box-shadow: 0 24px 80px rgba(0,0,0,.08);
    }
    h1,h2,h3 { line-height: 1.35; page-break-after: avoid; }
    h1 {
      font-size: 2.2rem;
      margin: 0 0 24px;
      padding-bottom: 18px;
      border-bottom: 2px solid var(--gold);
      color: var(--ink);
    }
    h2 {
      font-size: 1.45rem;
      margin-top: 2.4rem;
      margin-bottom: 1rem;
      color: var(--ink);
      border-left: 5px solid var(--gold);
      padding-left: 14px;
    }
    h3 {
      font-size: 1.1rem;
      margin-top: 1.6rem;
      margin-bottom: 0.6rem;
      color: var(--gold);
    }
    p, li, blockquote { font-size: 1rem; }
    p { margin: 0 0 1rem; text-align: justify; }
    ul, ol { margin: 0 0 1rem 1.4rem; padding: 0; }
    li { margin: 0.25rem 0; }
    blockquote {
      margin: 1.4rem 0;
      padding: 0.8rem 1rem 0.8rem 1.2rem;
      border-left: 4px solid var(--gold);
      background: #fbf6ea;
      color: #2f2a1f;
    }
    hr {
      border: 0;
      border-top: 1px solid var(--line);
      margin: 2rem 0;
    }
    img {
      max-width: 100%;
      display: block;
      margin: 1.2rem auto;
      border-radius: 10px;
      box-shadow: 0 18px 48px rgba(0,0,0,.08);
      page-break-inside: avoid;
    }
    code {
      font-family: "Cascadia Code","Consolas",monospace;
      background: rgba(138,106,47,.08);
      padding: 0.1rem 0.35rem;
      border-radius: 4px;
    }
    @page {
      size: A4;
      margin: 18mm 16mm 18mm 16mm;
    }
  </style>
</head>
<body>
  <main class="wrap">${body}</main>
</body>
</html>`;

  fs.writeFileSync(htmlOutput, html, "utf8");

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(`file:///${htmlOutput.replace(/\\/g, "/")}`, { waitUntil: "networkidle" });
  await page.pdf({
    path: pdfOutput,
    format: "A4",
    printBackground: true,
    margin: { top: "12mm", right: "10mm", bottom: "12mm", left: "10mm" }
  });
  await browser.close();
  console.log(pdfOutput);
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
