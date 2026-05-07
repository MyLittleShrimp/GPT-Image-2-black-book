from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "magazine-samples" / "assets"
OUT = ROOT / "magazine-samples"
APPENDIX_MD = ROOT / "07-附录完整版提示词中英对照.md"

W, H = 1920, 1080
INK = "#F3F0E8"
MUTED = "#BEB7AA"
GOLD = "#C9A85D"
LINE = (201, 168, 93, 58)

FONT_SANS = "C:/Windows/Fonts/msyh.ttc"
FONT_SERIF_BOLD = "C:/Windows/Fonts/STZHONGS.TTF"
FONT_SERIF = "C:/Windows/Fonts/simsun.ttc"


def ft(path: str, size: int):
    return ImageFont.truetype(path, size)


def fit_cover(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    target_w, target_h = size
    scale = max(target_w / img.width, target_h / img.height)
    resized = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
    x = (resized.width - target_w) // 2
    y = (resized.height - target_h) // 2
    return resized.crop((x, y, x + target_w, y + target_h))


def make_bg(name: str) -> Image.Image:
    img = fit_cover(Image.open(ASSETS / name).convert("RGBA"), (W, H))
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for i in range(W):
        alpha = int(100 * (1 - i / W))
        d.line([(i, 0), (i, H)], fill=(7, 8, 11, alpha))
    for i in range(H):
        alpha = int(120 * (i / H))
        d.line([(0, i), (W, i)], fill=(7, 8, 11, alpha))
    img.alpha_composite(overlay)
    return img


def wrap_text(draw, text, font_obj, max_width):
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        cur = ""
        for ch in para:
            t = cur + ch
            if draw.textbbox((0, 0), t, font=font_obj)[2] <= max_width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = ch
        if cur:
            lines.append(cur)
    return lines


def paragraph(draw, text, xy, font_obj, fill, max_width, gap=10):
    x, y = xy
    lines = wrap_text(draw, text, font_obj, max_width)
    _, _, _, h = draw.textbbox((0, 0), "字", font=font_obj)
    for line in lines:
        draw.text((x, y), line, font=font_obj, fill=fill)
        y += h + gap
    return y


def card(draw, box, title, body="", bullets=None, prompt=None, english=False):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=22, fill=(10, 12, 18, 188), outline=LINE, width=2)
    draw.text((x1 + 18, y1 + 16), title, font=ft(FONT_SANS, 18), fill=GOLD)
    cy = y1 + 50
    if body:
        cy = paragraph(draw, body, (x1 + 18, cy), ft(FONT_SANS, 20), INK, x2 - x1 - 36, 7) + 8
    if bullets:
        for bullet in bullets[:5]:
            draw.text((x1 + 18, cy), "•", font=ft(FONT_SANS, 20), fill=GOLD)
            cy = paragraph(draw, bullet, (x1 + 38, cy), ft(FONT_SANS, 19), INK, x2 - x1 - 56, 7) + 8
    if prompt:
        font_obj = ft(FONT_SANS if english else FONT_SERIF, 17 if english else 18)
        paragraph(draw, prompt, (x1 + 18, cy), font_obj, INK, x2 - x1 - 36, 4)


def first_sentence(text: str, limit: int = 78) -> str:
    text = " ".join(text.split())
    for sep in "。！？":
        idx = text.find(sep)
        if 0 < idx < limit:
            return text[: idx + 1]
    return text if len(text) <= limit else text[:limit].rstrip("，、；; ") + "…"


def tidy_text(text: str, max_lines: int = 11, max_chars: int = 430):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    kept = []
    total = 0
    for line in lines:
        candidate = line
        if len(kept) >= max_lines or total + len(candidate) > max_chars:
            kept.append("……")
            break
        kept.append(candidate)
        total += len(candidate)
    return "\n".join(kept)


def split_title(title: str) -> str:
    if len(title) <= 16:
        return title
    for mark in ["：", "，", "？"]:
        idx = title.find(mark)
        if 0 < idx < len(title) - 1:
            return title[: idx + 1] + "\n" + title[idx + 1 :].lstrip()
    mid = len(title) // 2
    return title[:mid] + "\n" + title[mid:]


def appendix_bg_name(num: int) -> str:
    if num in {1, 2, 3, 4, 10, 17, 27, 40}:
        return "bg-intro.png"
    if num >= 38:
        return "bg-risk.png"
    return "bg-analysis.png"


def parse_appendix():
    text = APPENDIX_MD.read_text(encoding="utf-8")
    pattern = re.compile(r"^## P(\d+)\s+(.+)$", re.M)
    matches = list(pattern.finditer(text))
    sections = []
    for idx, match in enumerate(matches):
        num = int(match.group(1))
        title = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        chunk = text[start:end]
        en = re.search(r"### 英文版\s*```text\n(.*?)\n```", chunk, re.S)
        zh = re.search(r"### 中文对照\s*```text\n(.*?)\n```", chunk, re.S)
        if en and zh:
            sections.append({"num": num, "title": title, "en": en.group(1).strip(), "zh": zh.group(1).strip()})
    return sections


def render_intro():
    canvas = make_bg("bg-intro.png")
    d = ImageDraw.Draw(canvas)
    ox = 90
    d.line((ox, 72, ox + 64, 72), fill=GOLD, width=2)
    d.text((ox + 84, 53), "BLACK BOOK / APPENDIX", font=ft(FONT_SANS, 21), fill=GOLD)
    d.text((W - 240, 53), "APPENDIX", font=ft(FONT_SANS, 18), fill=(243, 240, 232, 150))
    title = "附录：完整版提示词\n中英对照"
    ty = 126
    title_font = ft(FONT_SERIF_BOLD, 66)
    for i, line in enumerate(title.splitlines()):
        d.text((ox, ty + i * 82), line, font=title_font, fill=INK)
    cy = ty + 170
    cy = paragraph(
        d,
        "把结果背后的生成逻辑完整摊开，让中文读者也能看懂 GPT Image 2 是怎么工作的。",
        (ox, cy),
        ft(FONT_SANS, 24),
        GOLD,
        1500,
        8,
    ) + 18
    qbox = (ox, cy, W - 90, cy + 96)
    d.rounded_rectangle(qbox, radius=20, fill=(142, 110, 43, 210), outline=(201, 168, 93, 140), width=2)
    paragraph(d, "正文讲结果，附录讲方法；两者合在一起，才是这本黑皮书真正的价值。", (ox + 24, cy + 18), ft(FONT_SERIF, 26), (252, 248, 240), W - 160, 7)
    positions = [
        (ox, cy + 126, ox + 760, cy + 372),
        (ox + 790, cy + 126, W - 90, cy + 372),
        (ox, cy + 398, W - 90, cy + 640),
    ]
    card(d, positions[0], "附录说明", body="本章保留 40 页定稿 PPT 对应的英文完整版提示词与中文对照提示词。正文负责讲结果，附录负责把生成约束、版式要求与叙事意图完整摊开。")
    card(d, positions[1], "你会看到什么", bullets=["英文原始提示词", "中文对照提示词", "风格约束与版式约束", "叙事意图如何落到成稿"])
    card(d, positions[2], "阅读建议", body="先在正文里看原始成稿页与解构页，再翻到附录深挖对应页的完整提示词。这样最容易看懂 GPT Image 2 不是在“随机出图”，而是在执行复杂任务。")
    d.text((ox, H - 48), "附录用于深挖方法细节，不打断正文阅读节奏。", font=ft(FONT_SANS, 17), fill=MUTED)
    canvas.convert("RGB").save(OUT / "appendix-intro.png", quality=95)


def render_section(section: dict):
    num = section["num"]
    canvas = make_bg(appendix_bg_name(num))
    d = ImageDraw.Draw(canvas)
    ox = 90
    d.line((ox, 72, ox + 64, 72), fill=GOLD, width=2)
    d.text((ox + 84, 53), "BLACK BOOK / APPENDIX", font=ft(FONT_SANS, 21), fill=GOLD)
    d.text((W - 170, 53), f"P{num:02d}", font=ft(FONT_SANS, 18), fill=(243, 240, 232, 150))
    title = split_title(f"附录样张：{section['title']} 完整提示词中英对照")
    ty = 120
    title_font = ft(FONT_SERIF_BOLD, 56)
    for i, line in enumerate(title.splitlines()):
        d.text((ox, ty + i * 72), line, font=title_font, fill=INK)
    cy = ty + len(title.splitlines()) * 72 + 12
    cy = paragraph(d, first_sentence("把结果背后的生成逻辑完整摊开，让中文读者也能看懂 GPT Image 2 是怎么工作的。", 80), (ox, cy), ft(FONT_SANS, 22), GOLD, 1520, 7) + 18
    qbox = (ox, cy, W - 90, cy + 96)
    d.rounded_rectangle(qbox, radius=20, fill=(142, 110, 43, 210), outline=(201, 168, 93, 140), width=2)
    paragraph(d, "正文讲结果，附录讲方法；两者合在一起，才是这本黑皮书真正的价值。", (ox + 24, cy + 18), ft(FONT_SERIF, 24), (252, 248, 240), W - 160, 7)
    grid_y = cy + 124
    positions = [
        (ox, grid_y, ox + 550, grid_y + 252),
        (ox + 580, grid_y, W - 90, grid_y + 300),
        (ox, grid_y + 278, ox + 980, H - 110),
        (ox + 1010, grid_y + 326, W - 90, H - 110),
    ]
    card(d, positions[0], "附录说明", body=f"这一页收录的是 P{num:02d}《{section['title']}》的完整版提示词。英文尽量保留原始表达，中文负责把同样的约束翻译成更适合中文读者理解的方式。")
    card(d, positions[1], "这一页能看什么", bullets=["Prompt 结构怎么搭", "风格约束怎么写", "版式约束如何进入结果", "叙事意图怎么体现在画面里"])
    card(d, positions[2], "英文原始提示词", prompt=tidy_text(section["en"], max_lines=14, max_chars=620), english=True)
    card(d, positions[3], "中文对照提示词", prompt=tidy_text(section["zh"], max_lines=14, max_chars=520), english=False)
    d.text((ox, H - 48), "附录用于深挖方法细节，不打断正文阅读节奏。", font=ft(FONT_SANS, 17), fill=MUTED)
    canvas.convert("RGB").save(OUT / f"appendix-p{num:02d}.png", quality=95)


def main():
    render_intro()
    for section in parse_appendix():
        render_section(section)


if __name__ == "__main__":
    main()
