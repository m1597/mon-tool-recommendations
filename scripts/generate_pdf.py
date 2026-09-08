from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "MON-Tool-Recommendations.pdf"
SOURCES = [
    ("电脑软件", ROOT / "README.md"),
    ("浏览器插件", ROOT / "BROWSER-EXTENSIONS.md"),
    ("安卓软件", ROOT / "ANDROID-APPS.md"),
    ("网站", ROOT / "WEBSITES.md"),
]

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN_X = 1.65 * cm
MARGIN_TOP = 1.35 * cm
MARGIN_BOTTOM = 1.45 * cm
NAVY = colors.HexColor("#17233C")
BLUE = colors.HexColor("#3767E8")
PALE = colors.HexColor("#F3F6FC")
INK = colors.HexColor("#20283A")
MUTED = colors.HexColor("#667085")
LINE = colors.HexColor("#D9E1F2")

regular_font = Path("C:/Windows/Fonts/msyh.ttc")
bold_font = Path("C:/Windows/Fonts/msyhbd.ttc")
if not regular_font.exists():
    regular_font = Path("C:/Windows/Fonts/simhei.ttf")
if not bold_font.exists():
    bold_font = regular_font
pdfmetrics.registerFont(TTFont("CN", str(regular_font)))
pdfmetrics.registerFont(TTFont("CN-Bold", str(bold_font)))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="ToolTitleCN", fontName="CN-Bold", fontSize=21, leading=28, textColor=NAVY, spaceAfter=8))
styles.add(ParagraphStyle(name="CategoryCN", fontName="CN-Bold", fontSize=8.5, leading=11, textColor=BLUE, spaceAfter=4))
styles.add(ParagraphStyle(name="BodyCN", fontName="CN", fontSize=9.3, leading=14.5, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name="BulletCN", fontName="CN", fontSize=8.9, leading=13.6, leftIndent=10, firstLineIndent=-10, bulletIndent=0, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="CaptionCN", fontName="CN", fontSize=7.2, leading=10, textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8))
styles.add(ParagraphStyle(name="ContentsTitleCN", fontName="CN-Bold", fontSize=21, leading=28, textColor=NAVY, spaceAfter=11))
styles.add(ParagraphStyle(name="ContentsGroupCN", fontName="CN-Bold", fontSize=11, leading=16, textColor=BLUE, spaceBefore=5, spaceAfter=4))
styles.add(ParagraphStyle(name="ContentsItemCN", fontName="CN", fontSize=8.4, leading=12, textColor=INK, leftIndent=8))


def parse_document(category: str, path: Path):
    entries = []
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            current = {"category": category, "name": line[4:].strip(), "description": "", "fields": [], "image": None}
            entries.append(current)
        elif current is not None:
            image_match = re.match(r"!\[[^\]]*\]\(([^)]+)\)", line)
            field_match = re.match(r"- \*\*([^*]+)\*\*\s*(.*)", line)
            if image_match:
                current["image"] = image_match.group(1)
            elif field_match:
                current["fields"].append((field_match.group(1), field_match.group(2)))
            elif line and not line.startswith(">") and not current["description"]:
                current["description"] = line.strip()
    return entries


def markdown_inline(text: str) -> str:
    parts = []
    cursor = 0
    for match in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", text):
        parts.append(escape(text[cursor:match.start()]))
        label = escape(match.group(1))
        url = escape(match.group(2), {'"': "&quot;"})
        parts.append(f'<link href="{url}" color="#3767E8"><u>{label}</u></link>')
        cursor = match.end()
    parts.append(escape(text[cursor:]))
    return "".join(parts)


def fit_image(path: Path, max_width=16.8 * cm, max_height=8.7 * cm):
    with PILImage.open(path) as source:
        width, height = source.size
    scale = min(max_width / width, max_height / height)
    return Image(str(path), width=width * scale, height=height * scale, hAlign="CENTER")


def index_table(entries, first_number):
    midpoint = (len(entries) + 1) // 2
    rows = []
    for row in range(midpoint):
        cells = []
        for index in (row, row + midpoint):
            if index < len(entries):
                label = f"{first_number + index:02d}  {entries[index]['name']}"
                cells.append(Paragraph(escape(label), styles["ContentsItemCN"]))
            else:
                cells.append("")
        rows.append(cells)
    table = Table(rows, colWidths=[8.2 * cm, 8.2 * cm])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, PALE]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, LINE),
    ]))
    return table


def page_chrome(canvas, doc):
    canvas.saveState()
    page = canvas.getPageNumber()
    if page > 2:
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.6)
        canvas.line(MARGIN_X, 1.05 * cm, PAGE_WIDTH - MARGIN_X, 1.05 * cm)
        canvas.setFont("CN", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN_X, 0.62 * cm, "MON 常用工具推荐")
        canvas.drawRightString(PAGE_WIDTH - MARGIN_X, 0.62 * cm, str(page))
    canvas.restoreState()


def build_pdf():
    groups = [(category, parse_document(category, path)) for category, path in SOURCES]
    all_entries = [entry for _, entries in groups for entry in entries]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, rightMargin=MARGIN_X, leftMargin=MARGIN_X,
        topMargin=MARGIN_TOP, bottomMargin=MARGIN_BOTTOM,
        title="MON 常用工具完整推荐", author="MON",
        subject="电脑软件、浏览器插件、安卓软件与网站的功能、优点和使用入口",
    )

    desktop = groups[0][1]
    story = [Paragraph("总索引 · 电脑软件", styles["ContentsTitleCN"]), index_table(desktop, 1), Spacer(1, 0.35 * cm)]
    story.append(Paragraph("<b>选录原则：</b>笔者只推荐应用较为广泛、适合多数用户的软件、浏览器插件、安卓应用和网站；高度专门化、仅服务少数场景的软件与网站不纳入本清单。", styles["BodyCN"]))
    story.append(Paragraph("本文档没有封面，前两页直接提供四组总索引；仓库同时保留中文和英文 Markdown。", styles["BodyCN"]))

    story.append(PageBreak())
    story.append(Paragraph("总索引 · 浏览器插件 / 安卓软件 / 网站", styles["ContentsTitleCN"]))
    offset = len(desktop) + 1
    for category, entries in groups[1:]:
        story.append(Paragraph(f"{escape(category)}（{len(entries)} 项）", styles["ContentsGroupCN"]))
        story.append(index_table(entries, offset))
        offset += len(entries)

    for entry in all_entries:
        story.append(PageBreak())
        story.append(Paragraph(escape(entry["category"]), styles["CategoryCN"]))
        story.append(Paragraph(escape(entry["name"]), styles["ToolTitleCN"]))
        image_path = ROOT / entry["image"] if entry["image"] else None
        if image_path and image_path.exists():
            story.append(fit_image(image_path))
            story.append(Paragraph("图片来源：对应项目的官方网站、官方应用商店、官方账号、GitHub 或中立资料页面", styles["CaptionCN"]))
        story.append(Paragraph(markdown_inline(entry["description"]), styles["BodyCN"]))
        for label, value in entry["fields"]:
            story.append(Paragraph("• " + f"<b>{escape(label)}</b> {markdown_inline(value)}", styles["BulletCN"]))

    doc.build(story, onFirstPage=page_chrome, onLaterPages=page_chrome)
    print(f"{OUTPUT} ({len(all_entries)} entries)")


if __name__ == "__main__":
    build_pdf()