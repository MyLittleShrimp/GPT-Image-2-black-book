from __future__ import annotations

import json
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
VISUAL = ROOT / "visual-assets"
APPENDIX = ROOT / "appendix-pages-final"
OUT_HTML = ROOT / "GPT-Image-2-黑皮书-精简版.html"
OUT_PDF = ROOT / "GPT-Image-2-黑皮书-精简版.pdf"
OUT_PPTX = ROOT / "GPT-Image-2-黑皮书-精简版.pptx"
OUT_MANIFEST = ROOT / "magazine-samples" / "simplified-manifest.json"

SLIDE_W = 1920
SLIDE_H = 1080
PPTX_CX = 12192000
PPTX_CY = 6858000


def collect_pages() -> list[dict]:
    slides = sorted(VISUAL.glob("slide*.png"))
    appendix = [APPENDIX / f"gpt-appendix-p{i:02d}.png" for i in range(1, 41)]
    if len(slides) != 40:
        raise RuntimeError(f"Expected 40 PPT pages, found {len(slides)}")
    missing = [str(path) for path in appendix if not path.exists()]
    if missing:
        raise RuntimeError("Missing appendix pages:\n" + "\n".join(missing))

    pages: list[dict] = []
    for idx, path in enumerate(slides, 1):
        pages.append(
            {
                "kind": "slide",
                "num": idx,
                "title": f"P{idx:02d} PPT主页",
                "path": path,
                "folder": "visual-assets",
                "rel": f"./visual-assets/{path.name}",
            }
        )
    for idx, path in enumerate(appendix, 1):
        pages.append(
            {
                "kind": "appendix",
                "num": idx,
                "title": f"附录 P{idx:02d}",
                "path": path,
                "folder": "appendix-pages-final",
                "rel": f"./appendix-pages-final/{path.name}",
            }
        )
    return pages


def build_manifest(pages: list[dict]) -> None:
    payload = [
        {
            "kind": p["kind"],
            "num": p["num"],
            "title": p["title"],
            "path": p["path"].name,
            "folder": p["folder"],
        }
        for p in pages
    ]
    OUT_MANIFEST.write_text(json.dumps({"pages": payload}, ensure_ascii=False, indent=2), encoding="utf-8")


def build_pdf(pages: list[dict]) -> None:
    pdf = canvas.Canvas(str(OUT_PDF), pagesize=(SLIDE_W, SLIDE_H))
    for page in pages:
        img = Image.open(page["path"]).convert("RGB")
        pdf.drawImage(ImageReader(img), 0, 0, width=SLIDE_W, height=SLIDE_H)
        pdf.showPage()
    pdf.save()


def build_html(pages: list[dict]) -> None:
    js_pages = [
        {
            "title": p["title"],
            "src": p["rel"],
            "kind": p["kind"],
            "label": f"P{p['num']:02d}",
        }
        for p in pages
    ]
    payload = json.dumps(js_pages, ensure_ascii=False)
    html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>GPT Image 2 黑皮书·精简版</title>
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
      <div class="eyebrow">GPT IMAGE 2 BLACK BOOK · LITE</div>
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
      const metaMap = {{ slide: "PPT主页", appendix: "附录页" }};
      pageMeta.textContent = `${{page.label}} · ${{metaMap[page.kind] || "页面"}}`;
      progressFill.style.width = `${{((index + 1) / pages.length) * 100}}%`;
      bottomNote.textContent = `共 ${{pages.length}} 页`;
      document.title = `GPT Image 2 黑皮书精简版 · ${{page.title}}`;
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


def pptx_xml_escape(text: str) -> str:
    return escape(text, {'"': "&quot;"})


def write_pptx(pages: list[dict]) -> None:
    with zipfile.ZipFile(OUT_PPTX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml(len(pages)))
        zf.writestr("_rels/.rels", package_rels_xml())
        zf.writestr("docProps/app.xml", app_xml(len(pages)))
        zf.writestr("docProps/core.xml", core_xml())
        zf.writestr("ppt/presentation.xml", presentation_xml(len(pages)))
        zf.writestr("ppt/_rels/presentation.xml.rels", presentation_rels_xml(len(pages)))
        zf.writestr("ppt/slideMasters/slideMaster1.xml", slide_master_xml())
        zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", slide_master_rels_xml())
        zf.writestr("ppt/slideLayouts/slideLayout1.xml", slide_layout_xml())
        zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", slide_layout_rels_xml())
        zf.writestr("ppt/theme/theme1.xml", theme_xml())
        zf.writestr("ppt/presProps.xml", simple_xml("p:presentationPr"))
        zf.writestr("ppt/viewProps.xml", simple_xml("p:viewPr"))
        zf.writestr("ppt/tableStyles.xml", table_styles_xml())

        for idx, page in enumerate(pages, 1):
            media_name = f"image{idx}.png"
            zf.write(page["path"], f"ppt/media/{media_name}")
            zf.writestr(f"ppt/slides/slide{idx}.xml", slide_xml(idx, page["title"]))
            zf.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels", slide_rels_xml(media_name))


def content_types_xml(count: int) -> str:
    slides = "\n".join(
        f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for i in range(1, count + 1)
    )
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>
  <Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>
  <Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>
  {slides}
</Types>'''


def package_rels_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''


def presentation_xml(count: int) -> str:
    slide_ids = "\n".join(
        f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, count + 1)
    )
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId{count + 1}"/></p:sldMasterIdLst>
  <p:sldIdLst>{slide_ids}</p:sldIdLst>
  <p:sldSz cx="{PPTX_CX}" cy="{PPTX_CY}" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>'''


def presentation_rels_xml(count: int) -> str:
    rels = [
        f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        for i in range(1, count + 1)
    ]
    rels.extend(
        [
            f'<Relationship Id="rId{count + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>',
            f'<Relationship Id="rId{count + 2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>',
            f'<Relationship Id="rId{count + 3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>',
            f'<Relationship Id="rId{count + 4}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>',
            f'<Relationship Id="rId{count + 5}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>',
        ]
    )
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n  ' + "\n  ".join(rels) + "\n</Relationships>"


def slide_xml(idx: int, title: str) -> str:
    name = pptx_xml_escape(title)
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld name="{name}">
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      <p:pic>
        <p:nvPicPr><p:cNvPr id="2" name="{name}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>
        <p:blipFill><a:blip r:embed="rId1"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
        <p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{PPTX_CX}" cy="{PPTX_CY}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
      </p:pic>
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>'''


def slide_rels_xml(media_name: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{media_name}"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
</Relationships>'''


def slide_master_xml() -> str:
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>'''


def slide_master_rels_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>'''


def slide_layout_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>'''


def slide_layout_rels_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>'''


def theme_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="BlackBook">
  <a:themeElements>
    <a:clrScheme name="BlackBook"><a:dk1><a:srgbClr val="000000"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="1F1F1F"/></a:dk2><a:lt2><a:srgbClr val="EEECE1"/></a:lt2><a:accent1><a:srgbClr val="C9A85D"/></a:accent1><a:accent2><a:srgbClr val="D84B45"/></a:accent2><a:accent3><a:srgbClr val="6E737C"/></a:accent3><a:accent4><a:srgbClr val="F5F5F0"/></a:accent4><a:accent5><a:srgbClr val="2A2D33"/></a:accent5><a:accent6><a:srgbClr val="0E0F12"/></a:accent6><a:hlink><a:srgbClr val="C9A85D"/></a:hlink><a:folHlink><a:srgbClr val="8A6A2F"/></a:folHlink></a:clrScheme>
    <a:fontScheme name="BlackBook"><a:majorFont><a:latin typeface="Microsoft YaHei"/></a:majorFont><a:minorFont><a:latin typeface="Microsoft YaHei"/></a:minorFont></a:fontScheme>
    <a:fmtScheme name="BlackBook"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>
  </a:themeElements>
</a:theme>'''


def simple_xml(tag: str) -> str:
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><{tag} xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>'


def table_styles_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'''


def app_xml(count: int) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex</Application><PresentationFormat>On-screen Show (16:9)</PresentationFormat><Slides>{count}</Slides>
</Properties>'''


def core_xml() -> str:
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>GPT Image 2 黑皮书精简版</dc:title><dc:creator>Codex</dc:creator>
</cp:coreProperties>'''


def main() -> None:
    pages = collect_pages()
    build_manifest(pages)
    build_html(pages)
    build_pdf(pages)
    write_pptx(pages)
    print(f"Built {len(pages)} pages")
    print(OUT_HTML)
    print(OUT_PDF)
    print(OUT_PPTX)


if __name__ == "__main__":
    main()
