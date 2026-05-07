from __future__ import annotations

import re
from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.pdfmetrics import registerFont
from reportlab.platypus import (
    HRFlowable,
    Image,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)


ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "book.md"
OUT = ROOT / "GPT-Image-2-黑皮书.pdf"


registerFont(UnicodeCIDFont("STSong-Light"))


styles = getSampleStyleSheet()
base = ParagraphStyle(
    "BaseCN",
    parent=styles["BodyText"],
    fontName="STSong-Light",
    fontSize=11.5,
    leading=19,
    textColor=colors.HexColor("#151515"),
    alignment=TA_JUSTIFY,
    spaceAfter=8,
)
title_style = ParagraphStyle(
    "TitleCN",
    parent=base,
    fontSize=24,
    leading=32,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#151515"),
    spaceAfter=16,
)
subtitle_style = ParagraphStyle(
    "SubtitleCN",
    parent=base,
    fontSize=12.5,
    leading=20,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#8A6A2F"),
    spaceAfter=18,
)
h2_style = ParagraphStyle(
    "H2CN",
    parent=base,
    fontSize=17,
    leading=25,
    textColor=colors.HexColor("#151515"),
    alignment=TA_LEFT,
    spaceBefore=14,
    spaceAfter=10,
)
h3_style = ParagraphStyle(
    "H3CN",
    parent=base,
    fontSize=13.5,
    leading=21,
    textColor=colors.HexColor("#8A6A2F"),
    alignment=TA_LEFT,
    spaceBefore=10,
    spaceAfter=6,
)
quote_style = ParagraphStyle(
    "QuoteCN",
    parent=base,
    leftIndent=12,
    rightIndent=6,
    borderPadding=8,
    borderWidth=0.5,
    borderColor=colors.HexColor("#D6C7A4"),
    backColor=colors.HexColor("#FBF6EA"),
    textColor=colors.HexColor("#2F2A1F"),
    spaceBefore=8,
    spaceAfter=10,
)
list_style = ParagraphStyle(
    "ListCN",
    parent=base,
    leftIndent=6,
    firstLineIndent=0,
    spaceAfter=2,
)


def clean_inline(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1（\2）", text)
    text = text.replace("**", "")
    text = text.replace("`", "")
    return escape(text)


def add_page_number(canvas, doc):
    canvas.setFont("STSong-Light", 9)
    canvas.setFillColor(colors.HexColor("#7A715F"))
    canvas.drawRightString(A4[0] - 15 * mm, 10 * mm, f"{doc.page}")


def build_story() -> list:
    story = []
    lines = SRC.read_text(encoding="utf-8").splitlines()
    bullet_buffer: list[str] = []

    def flush_bullets():
        nonlocal bullet_buffer
        if not bullet_buffer:
            return
        items = [
            ListItem(Paragraph(clean_inline(item), list_style), leftIndent=0)
            for item in bullet_buffer
        ]
        story.append(
            ListFlowable(
                items,
                bulletType="bullet",
                start="circle",
                leftIndent=14,
                bulletFontName="STSong-Light",
                bulletFontSize=10,
            )
        )
        story.append(Spacer(1, 4))
        bullet_buffer = []

    for raw in lines:
        line = raw.rstrip()

        if not line.strip():
            flush_bullets()
            story.append(Spacer(1, 4))
            continue

        if line.startswith("---"):
            flush_bullets()
            story.append(Spacer(1, 6))
            story.append(HRFlowable(width="100%", thickness=0.7, color=colors.HexColor("#D6C7A4")))
            story.append(Spacer(1, 8))
            continue

        if line.startswith("# "):
            flush_bullets()
            story.append(Paragraph(clean_inline(line[2:]), title_style))
            continue

        if line.startswith("> "):
            flush_bullets()
            story.append(Paragraph(clean_inline(line[2:]), subtitle_style))
            continue

        if line.startswith("## "):
            flush_bullets()
            story.append(Paragraph(clean_inline(line[3:]), h2_style))
            continue

        if line.startswith("### "):
            flush_bullets()
            story.append(Paragraph(clean_inline(line[4:]), h3_style))
            continue

        if line.startswith("- "):
            bullet_buffer.append(line[2:].strip())
            continue

        if re.match(r"^!\[.*\]\((.+)\)$", line.strip()):
            flush_bullets()
            match = re.match(r"^!\[.*\]\((.+)\)$", line.strip())
            if match:
                img_path = (SRC.parent / match.group(1)).resolve()
                if img_path.exists():
                    img = Image(str(img_path))
                    img._restrictSize(160 * mm, 90 * mm)
                    story.append(img)
                    story.append(Spacer(1, 8))
            continue

        if line.startswith("> **") or line.startswith(">"):
            flush_bullets()
            story.append(Paragraph(clean_inline(line.lstrip("> ").strip()), quote_style))
            continue

        flush_bullets()
        story.append(Paragraph(clean_inline(line), base))

    flush_bullets()
    return story


def main():
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        title="GPT Image 2 黑皮书",
        author="OpenAI Codex",
    )
    story = build_story()
    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(OUT)


if __name__ == "__main__":
    main()
