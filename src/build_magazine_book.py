from __future__ import annotations

import json
import re
from pathlib import Path

from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
BOOK_MD = ROOT / "GPT-Image-2-黑皮书-正文+中英对照附录完整版.md"
APPENDIX_MD = ROOT / "07-附录完整版提示词中英对照.md"
VISUAL = ROOT / "visual-assets"
DECON = ROOT / "magazine-samples"
GPT_DECON = DECON / "gpt-decon"
APPENDIX_PAGES = ROOT / "appendix-pages-final"
OUT_HTML = ROOT / "GPT-Image-2-黑皮书-电子画册.html"
OUT_PDF = ROOT / "GPT-Image-2-黑皮书-电子画册.pdf"
OUT_MANIFEST = ROOT / "magazine-samples" / "magazine-manifest.json"


def parse_sections():
    text = BOOK_MD.read_text(encoding="utf-8")
    body = text.split("# 附录", 1)[0]
    pattern = re.compile(r"^## P(\d+)｜(.+)$", re.M)
    matches = list(pattern.finditer(body))
    sections = []
    for idx, match in enumerate(matches):
        num = int(match.group(1))
        title = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        chunk = body[start:end]
        img_match = re.search(r"!\[P\d+\]\(([^)]+)\)", chunk)
        if not img_match:
            continue
        slide_rel = img_match.group(1).replace("./", "")
        sections.append(
            {
                "num": num,
                "title": title,
                "slide": ROOT / slide_rel,
                "decon": decon_path(num),
            }
        )
    return sections


def decon_path(num: int) -> Path:
    approved_samples = {
        1: GPT_DECON / "gpt-decon-p01.png",
        11: GPT_DECON / "gpt-decon-p11.png",
        39: GPT_DECON / "gpt-decon-p39.png",
    }
    return approved_samples.get(num, DECON / f"gpt-decon-p{num:02d}.png")


def parse_appendix_sections():
    text = APPENDIX_MD.read_text(encoding="utf-8")
    pattern = re.compile(r"^## P(\d+)\s+(.+)$", re.M)
    return [
        {
            "num": int(m.group(1)),
            "title": m.group(2).strip(),
            "path": APPENDIX_PAGES / f"gpt-appendix-p{int(m.group(1)):02d}.png",
        }
        for m in pattern.finditer(text)
    ]


def build_manifest(sections, appendix_sections):
    pages = []
    for sec in sections:
        pages.append(
            {
                "kind": "slide",
                "num": sec["num"],
                "title": f"P{sec['num']:02d} 原始成稿页",
                "path": sec["slide"].name,
                "folder": "visual-assets",
            }
        )
        pages.append(
            {
                "kind": "decon",
                "num": sec["num"],
                "title": f"P{sec['num']:02d} 解构页",
                "path": sec["decon"].name,
                "folder": sec["decon"].parent.relative_to(ROOT).as_posix(),
            }
        )
    for sec in appendix_sections:
        pages.append(
            {
                "kind": "appendix",
                "num": sec["num"],
                "title": f"附录 P{sec['num']:02d} · {sec['title']}",
                "path": sec["path"].name,
                "folder": "appendix-pages-final",
            }
        )
    OUT_MANIFEST.write_text(json.dumps({"pages": pages}, ensure_ascii=False, indent=2), encoding="utf-8")
    return pages


def build_pdf(sections, appendix_sections):
    pdf = canvas.Canvas(str(OUT_PDF), pagesize=(1920, 1080))
    for sec in sections:
        for path in (sec["slide"], sec["decon"]):
            img = Image.open(path).convert("RGB")
            pdf.drawImage(ImageReader(img), 0, 0, width=1920, height=1080)
            pdf.showPage()
    for path in [sec["path"] for sec in appendix_sections]:
        img = Image.open(path).convert("RGB")
        pdf.drawImage(ImageReader(img), 0, 0, width=1920, height=1080)
        pdf.showPage()
    pdf.save()


def build_html(pages):
    js_pages = []
    for p in pages:
        js_pages.append(
            {
                "title": p["title"],
                "src": f"./{p['folder']}/{p['path']}",
                "kind": p["kind"],
                "label": f"P{p['num']:02d}",
            }
        )
    payload = json.dumps(js_pages, ensure_ascii=False)
    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>GPT Image 2 黑皮书·电子画册</title>
  <style>
    :root {{
      --bg:#07080b;
      --panel:rgba(10,12,18,.86);
      --text:#f4f0e8;
      --muted:#bdb7aa;
      --gold:#c9a85d;
      --line:rgba(201,168,93,.35);
    }}
    * {{ box-sizing:border-box; }}
    html,body {{
      margin:0; background:var(--bg); color:var(--text);
      font-family:"Microsoft YaHei UI","Microsoft YaHei",sans-serif;
      height:100%;
    }}
    body.ui-hidden .chrome {{ opacity:0; pointer-events:none; }}
    body.ui-hidden .edge-btn {{ opacity:0; pointer-events:none; }}
    .shell {{
      position:fixed; inset:0;
      display:flex; align-items:center; justify-content:center;
      background:
        radial-gradient(circle at 20% 10%, rgba(201,168,93,.08), transparent 28%),
        radial-gradient(circle at 80% 85%, rgba(201,168,93,.05), transparent 26%),
        #07080b;
    }}
    .page-wrap {{
      width:min(96vw, 177.78vh);
      aspect-ratio:16 / 9;
      position:relative;
      border:1px solid rgba(201,168,93,.18);
      box-shadow:0 28px 80px rgba(0,0,0,.45);
      border-radius:18px;
      overflow:hidden;
      background:#000;
    }}
    .page-wrap img {{
      width:100%; height:100%; object-fit:contain; display:block; background:#000;
    }}
    .chrome {{
      position:fixed; left:24px; top:24px;
      display:flex; gap:14px; align-items:flex-start;
      transition:opacity .2s ease;
    }}
    .badge, .pager {{
      background:var(--panel); border:1px solid var(--line); border-radius:16px;
      padding:14px 18px; backdrop-filter: blur(12px);
    }}
    .badge .eyebrow {{
      color:var(--gold); font-size:12px; letter-spacing:.18em; text-transform:uppercase;
    }}
    .badge .title {{
      margin-top:8px; font-size:18px; line-height:1.45; max-width:380px;
    }}
    .badge .hint {{
      margin-top:8px; font-size:12px; color:var(--muted);
    }}
    .pager {{
      position:fixed; right:24px; top:24px; min-width:118px; text-align:right;
      transition:opacity .2s ease;
    }}
    .pager .num {{ font-size:26px; font-weight:700; color:var(--gold); }}
    .pager .meta {{ font-size:12px; color:var(--muted); margin-top:4px; }}
    .edge-btn {{
      position:fixed; top:50%; transform:translateY(-50%);
      width:56px; height:56px; border-radius:50%;
      border:1px solid var(--line); background:rgba(10,12,18,.82);
      color:var(--text); font-size:24px; cursor:pointer;
      display:flex; align-items:center; justify-content:center;
      backdrop-filter: blur(12px);
      transition:opacity .2s ease, background .2s ease;
    }}
    .edge-btn:hover {{ background:rgba(16,18,26,.95); }}
    .prev {{ left:24px; }}
    .next {{ right:24px; }}
    .bottom-bar {{
      position:fixed; left:24px; right:24px; top:auto; bottom:22px;
      display:flex; align-items:center; gap:16px;
      transition:opacity .2s ease;
    }}
    .progress {{
      flex:1; height:8px; border-radius:999px; overflow:hidden;
      background:rgba(255,255,255,.08); border:1px solid rgba(201,168,93,.18);
    }}
    .progress > div {{
      height:100%; width:0%;
      background:linear-gradient(90deg, rgba(201,168,93,.65), rgba(201,168,93,1));
    }}
    .bottom-note {{
      min-width:210px; text-align:right; font-size:12px; color:var(--muted);
    }}
    .toggle-ui {{
      position:fixed; bottom:78px; right:24px;
      border:1px solid var(--line); background:rgba(10,12,18,.82);
      color:var(--text); border-radius:999px; padding:10px 14px; cursor:pointer;
    }}
    body.ui-hidden .toggle-ui {{ opacity:.55; }}
  </style>
</head>
<body>
  <div class="shell">
    <div class="page-wrap"><img id="pageImage" alt="page" /></div>
  </div>

  <div class="chrome badge">
    <div>
      <div class="eyebrow">GPT IMAGE 2 BLACK BOOK</div>
      <div class="title" id="pageTitle"></div>
      <div class="hint">左右方向键翻页，H 隐藏界面，F 全屏</div>
    </div>
  </div>

  <div class="pager chrome">
    <div class="num" id="pageNum"></div>
    <div class="meta" id="pageMeta"></div>
  </div>

  <button class="edge-btn prev" id="prevBtn" aria-label="上一页">‹</button>
  <button class="edge-btn next" id="nextBtn" aria-label="下一页">›</button>

  <div class="bottom-bar chrome">
    <div class="progress"><div id="progressFill"></div></div>
    <div class="bottom-note" id="bottomNote"></div>
  </div>

  <button class="toggle-ui" id="toggleBtn">隐藏界面</button>

  <script>
    const pages = {payload};
    let index = 0;
    const pageImage = document.getElementById("pageImage");
    const pageTitle = document.getElementById("pageTitle");
    const pageNum = document.getElementById("pageNum");
    const pageMeta = document.getElementById("pageMeta");
    const progressFill = document.getElementById("progressFill");
    const bottomNote = document.getElementById("bottomNote");
    const toggleBtn = document.getElementById("toggleBtn");

    function render() {{
      const page = pages[index];
      pageImage.src = page.src;
      pageTitle.textContent = page.title;
      pageNum.textContent = String(index + 1).padStart(2, "0");
      const metaMap = {{
        slide: "原始成稿页",
        decon: "解构页",
        appendix: "附录页",
        "appendix-intro": "附录章节页"
      }};
      pageMeta.textContent = `${{page.label}} · ${{metaMap[page.kind] || "页面"}}`;
      progressFill.style.width = `${{((index + 1) / pages.length) * 100}}%`;
      bottomNote.textContent = `共 ${{pages.length}} 页`;
      document.title = `GPT Image 2 黑皮书 · ${{page.title}}`;
    }}
    function next() {{ index = (index + 1) % pages.length; render(); }}
    function prev() {{ index = (index - 1 + pages.length) % pages.length; render(); }}
    function toggleUI() {{
      document.body.classList.toggle("ui-hidden");
      toggleBtn.textContent = document.body.classList.contains("ui-hidden") ? "显示界面" : "隐藏界面";
    }}

    document.getElementById("nextBtn").addEventListener("click", next);
    document.getElementById("prevBtn").addEventListener("click", prev);
    toggleBtn.addEventListener("click", toggleUI);

    window.addEventListener("keydown", (e) => {{
      if (e.key === "ArrowRight" || e.key === "PageDown" || e.key === " ") next();
      if (e.key === "ArrowLeft" || e.key === "PageUp") prev();
      if (e.key.toLowerCase() === "h") toggleUI();
      if (e.key.toLowerCase() === "f") {{
        if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
        else document.exitFullscreen?.();
      }}
      if (e.key === "Home") {{ index = 0; render(); }}
      if (e.key === "End") {{ index = pages.length - 1; render(); }}
    }});

    render();
  </script>
</body>
</html>
"""
    OUT_HTML.write_text(html, encoding="utf-8")


def main():
    sections = parse_sections()
    appendix_sections = parse_appendix_sections()
    pages = build_manifest(sections, appendix_sections)
    build_pdf(sections, appendix_sections)
    build_html(pages)


if __name__ == "__main__":
    main()
