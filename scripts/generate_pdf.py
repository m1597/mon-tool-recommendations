from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import CondPageBreak, Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "MON-Tool-Recommendations.pdf"
COVER = ROOT / "assets" / "cover" / "mon-tools-cover.jpg"
README = ROOT / "README.md"
PURPOSES = {
    "OBS Studio": "录屏、直播与场景制作", "Bandicam": "Windows 屏幕与游戏录制", "Typora": "Markdown 写作与排版", "福昕 PDF 阅读器（Foxit PDF Reader）": "PDF 阅读、批注与签署",
    "Serpent": "数字素材管理", "draw.io（diagrams.net）": "流程图与架构图绘制", "Watt Toolkit": "Steam 等游戏平台工具箱", "CC Switch": "AI 编程客户端配置切换",
    "ChatGPT（Codex）": "AI 对话、编程与任务执行", "Geek Uninstaller": "软件卸载与残留清理", "DeskBox": "Windows 桌面整理", "Escrcpy": "电脑投屏与控制安卓设备",
    "Everything": "Windows 文件快速搜索", "PowerToys": "Windows 效率增强工具集", "WizTree": "磁盘空间分析", "火绒安全软件": "恶意程序防护与系统工具",
    "DeepSeek Harness": "AI 编程智能体运行环境", "Clash Verge Rev": "跨平台代理与配置管理", "Neat Download Manager": "轻量多线程下载管理", "Internet Download Manager": "浏览器下载接管与加速",
    "qBittorrent": "开源 BT 下载", "SakuraFrp 启动器": "内网穿透与端口映射", "foobar2000": "本地音乐播放与曲库管理", "Honeyview": "图片与漫画快速浏览",
    "PotPlayer（64 位）": "本地与网络音视频播放", "Spotify": "音乐与播客流媒体", "Kazumi": "规则驱动的番剧观看", "Lossless Scaling": "游戏缩放与帧生成",
    "AdGuard 广告拦截器": "广告与跟踪器过滤", "篡改猴（Tampermonkey）": "用户脚本管理与运行", "青柠起始页": "浏览器新标签页与快捷入口", "浮图秀（PhotoShow）": "悬停预览网页图片",
    "扩展管理器（Extension Manager）": "浏览器扩展集中管理", "NeatDownloadManager Extension": "浏览器下载发送到 NDM", "IDM Integration Module": "浏览器下载发送到 IDM", "Bilibili Evolved": "哔哩哔哩界面与功能增强",
    "bilibili Pro": "哔哩哔哩视频下载辅助", "下载视频小助手": "B站与抖音视频保存辅助",
    "LocalSend": "局域网跨平台文件传输", "MT 管理器": "文件管理与 APK 分析", "Via 浏览器": "轻量移动浏览器", "LX Music（洛雪音乐）": "跨平台音乐播放与歌单管理",
    "Shizuku": "ADB 或 Root 权限桥接", "GKD": "基于规则的界面自动操作", "清浊": "安卓存储清理", "Scene": "安卓性能监控与调优",
    "Nexus Mods": "游戏模组发现与管理", "GameBanana": "游戏模组与创作社区", "GitHub": "代码托管、协作与软件发布", "Z-Library（谨慎使用）": "电子书与文章元数据检索",
}

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN_X = 1.55 * cm
MARGIN_TOP = 1.25 * cm
MARGIN_BOTTOM = 1.4 * cm
NAVY = colors.HexColor("#15424A")
BLUE = colors.HexColor("#00A6A6")
TEAL_DARK = colors.HexColor("#087F86")
PALE = colors.HexColor("#EAF7F7")
PALE_ALT = colors.HexColor("#F7FBFB")
INK = colors.HexColor("#25383B")
MUTED = colors.HexColor("#607579")
LINE = colors.HexColor("#B8DFDF")

regular_font = Path("C:/Windows/Fonts/msyh.ttc")
bold_font = Path("C:/Windows/Fonts/msyhbd.ttc")
if not regular_font.exists():
    regular_font = Path("C:/Windows/Fonts/simhei.ttf")
if not bold_font.exists():
    bold_font = regular_font
pdfmetrics.registerFont(TTFont("CN", str(regular_font)))
pdfmetrics.registerFont(TTFont("CN-Bold", str(bold_font)))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="ToolTitleCN", fontName="CN-Bold", fontSize=14.5, leading=19, textColor=NAVY, keepWithNext=True))
styles.add(ParagraphStyle(name="ToolNumberCN", fontName="CN-Bold", fontSize=11, leading=15, textColor=colors.white, alignment=1))
styles.add(ParagraphStyle(name="GroupTitleCN", fontName="CN-Bold", fontSize=20, leading=27, textColor=colors.white, keepWithNext=True))
styles.add(ParagraphStyle(name="GroupMetaCN", fontName="CN", fontSize=7.5, leading=10, textColor=colors.HexColor("#D9FFFF"), alignment=2))
styles.add(ParagraphStyle(name="BodyCN", fontName="CN", fontSize=8.4, leading=12.8, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="FieldLabelCN", fontName="CN-Bold", fontSize=7.7, leading=11.5, textColor=TEAL_DARK))
styles.add(ParagraphStyle(name="FieldBodyCN", fontName="CN", fontSize=7.7, leading=11.5, textColor=INK))
styles.add(ParagraphStyle(name="CaptionCN", fontName="CN", fontSize=6.7, leading=9, textColor=MUTED, alignment=1, spaceBefore=2, spaceAfter=5))
styles.add(ParagraphStyle(name="ContentsTitleCN", fontName="CN-Bold", fontSize=22, leading=28, textColor=NAVY, spaceAfter=8))
styles.add(ParagraphStyle(name="ContentsGroupCN", fontName="CN-Bold", fontSize=8.5, leading=11, textColor=TEAL_DARK, spaceBefore=2, spaceAfter=1))
styles.add(ParagraphStyle(name="ContentsItemCN", fontName="CN", fontSize=6.7, leading=8.7, textColor=BLUE, leftIndent=5))


def parse_groups(path: Path):
    categories = ["电脑软件", "浏览器插件", "安卓软件", "网站"]
    groups = {category: [] for category in categories}
    current_category = None
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            current_category = heading if heading in groups else None
            current = None
        elif line.startswith("### ") and current_category:
            current = {"category": current_category, "name": line[4:].strip(), "description": "", "fields": [], "image": None}
            groups[current_category].append(current)
        elif current is not None:
            image_match = re.match(r"!\[[^\]]*\]\(([^)]+)\)", line)
            field_match = re.match(r"- \*\*([^*]+)\*\*\s*(.*)", line)
            if image_match:
                current["image"] = image_match.group(1)
            elif field_match:
                current["fields"].append((field_match.group(1), field_match.group(2)))
            elif line and not line.startswith(">") and not current["description"]:
                current["description"] = line.strip()
    return [(category, groups[category]) for category in categories]


def markdown_inline(text: str) -> str:
    parts = []
    cursor = 0
    for match in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", text):
        parts.append(escape(text[cursor:match.start()]))
        label = escape(match.group(1))
        url = escape(match.group(2), {'"': "&quot;"})
        parts.append(f'<link href="{url}" color="#00A6A6"><u>{label}</u></link>')
        cursor = match.end()
    parts.append(escape(text[cursor:]))
    return "".join(parts)


def fit_image(path: Path, max_width=13.6 * cm, max_height=5.8 * cm):
    with PILImage.open(path) as source:
        width, height = source.size
    scale = min(max_width / width, max_height / height)
    return Image(str(path), width=width * scale, height=height * scale, hAlign="CENTER")


def directory_table(entries):
    rows = []
    for entry in entries:
        number = entry["number"]
        name = escape(entry["name"])
        purpose = escape(PURPOSES[entry["name"]])
        line = f'<link href="#entry-{number:03d}" color="#00A6A6"><b>{number:02d}  {name}</b></link><font color="#25383B">  —  {purpose}</font>'
        rows.append([Paragraph(line, styles["ContentsItemCN"])])
    table = Table(rows, colWidths=[16.7 * cm])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, PALE_ALT]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 0.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, LINE),
    ]))
    return table


def group_banner(category, group_index, item_count):
    number = Paragraph(f"{group_index:02d}", styles["ToolNumberCN"])
    title = Paragraph(escape(category), styles["GroupTitleCN"])
    meta = Paragraph(f"CHAPTER · {item_count} 项", styles["GroupMetaCN"])
    table = Table([[number, title, meta]], colWidths=[1.35 * cm, 10.7 * cm, 4.65 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL_DARK),
        ("BACKGROUND", (0, 0), (0, 0), BLUE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("LINEBELOW", (0, 0), (-1, -1), 2, BLUE),
    ]))
    return table


def tool_banner(entry):
    number = entry["number"]
    number_cell = Paragraph(f"{number:02d}", styles["ToolNumberCN"])
    title_cell = Paragraph(f'<a name="entry-{number:03d}"/>{escape(entry["name"])}', styles["ToolTitleCN"])
    table = Table([[number_cell, title_cell]], colWidths=[1.35 * cm, 15.35 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), BLUE),
        ("BACKGROUND", (1, 0), (1, 0), PALE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
        ("LINEBELOW", (1, 0), (1, 0), 1.2, BLUE),
    ]))
    return table


def details_table(fields):
    rows = []
    for label, value in fields:
        rows.append([
            Paragraph(escape(label), styles["FieldLabelCN"]),
            Paragraph(markdown_inline(value), styles["FieldBodyCN"]),
        ])
    table = Table(rows, colWidths=[2.45 * cm, 14.25 * cm])
    table.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [PALE_ALT, colors.white]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, LINE),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
    ]))
    return table

def draw_cover(canvas):
    source = ImageReader(str(COVER))
    width, height = source.getSize()
    scale = max(PAGE_WIDTH / width, PAGE_HEIGHT / height)
    draw_width, draw_height = width * scale, height * scale
    canvas.drawImage(source, (PAGE_WIDTH - draw_width) / 2, (PAGE_HEIGHT - draw_height) / 2, draw_width, draw_height, mask="auto")
    canvas.saveState()
    try:
        canvas.setFillAlpha(0.68)
    except AttributeError:
        pass
    canvas.setFillColor(colors.HexColor("#101722"))
    canvas.rect(0, 0, PAGE_WIDTH, 5.25 * cm, fill=1, stroke=0)
    try:
        canvas.setFillAlpha(1)
    except AttributeError:
        pass
    canvas.setFillColor(colors.white)
    canvas.setFont("CN-Bold", 24)
    canvas.drawString(1.55 * cm, 3.2 * cm, "MON 常用工具推荐")
    canvas.setFont("CN", 10.5)
    canvas.drawString(1.58 * cm, 2.35 * cm, "电脑软件 · 浏览器插件 · 安卓软件 · 网站")
    canvas.setFont("CN", 7.2)
    canvas.setFillColor(colors.HexColor("#D9E1F2"))
    canvas.drawString(1.58 * cm, 1.35 * cm, "封面图片由用户提供，原图署名信息保留")
    canvas.restoreState()


def page_chrome(canvas, doc):
    canvas.saveState()
    page = canvas.getPageNumber()
    if page == 1:
        draw_cover(canvas)
    else:
        canvas.setFillColor(TEAL_DARK)
        canvas.rect(0, PAGE_HEIGHT - 0.18 * cm, PAGE_WIDTH, 0.18 * cm, fill=1, stroke=0)
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.6)
        canvas.line(MARGIN_X, 1.02 * cm, PAGE_WIDTH - MARGIN_X, 1.02 * cm)
        canvas.setFont("CN", 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawString(MARGIN_X, 0.59 * cm, "MON 常用工具推荐  ·  ElegantBook 风格版")
        canvas.setFillColor(BLUE)
        canvas.circle(PAGE_WIDTH - MARGIN_X - 0.15 * cm, 0.63 * cm, 0.32 * cm, fill=1, stroke=0)
        canvas.setFont("CN-Bold", 6.8)
        canvas.setFillColor(colors.white)
        canvas.drawCentredString(PAGE_WIDTH - MARGIN_X - 0.15 * cm, 0.53 * cm, str(page))
    canvas.restoreState()


def build_pdf():
    groups = parse_groups(README)
    all_entries = [entry for _, entries in groups for entry in entries]
    for number, entry in enumerate(all_entries, 1):
        entry["number"] = number
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=MARGIN_X, leftMargin=MARGIN_X, topMargin=MARGIN_TOP, bottomMargin=MARGIN_BOTTOM, title="MON 常用工具完整推荐", author="MON", subject="电脑软件、浏览器插件、安卓软件与网站的功能、优点和使用入口")

    story = [Spacer(1, 25.2 * cm), PageBreak()]
    story.append(Paragraph("目录", styles["ContentsTitleCN"]))
    for category, entries in groups:
        story.append(Paragraph(f"{escape(category)}（{len(entries)} 项）", styles["ContentsGroupCN"]))
        story.append(directory_table(entries))
    story.append(Spacer(1, 0.15 * cm))
    story.append(Paragraph("点击名称可跳转到对应条目。笔者只推荐应用较为广泛、适合多数用户的项目；高度专门化、仅服务少数场景的软件与网站不纳入本清单。", styles["BodyCN"]))
    story.append(PageBreak())
    for group_index, (category, entries) in enumerate(groups):
        if group_index > 0:
            story.append(PageBreak())
        story.append(Paragraph(f'<a name="group-{group_index + 1}"/>', styles["BodyCN"]))
        story.append(group_banner(category, group_index + 1, len(entries)))
        story.append(Spacer(1, 0.35 * cm))
        for entry in entries:
            number = entry["number"]
            story.append(CondPageBreak(12.2 * cm))
            story.append(tool_banner(entry))
            story.append(Spacer(1, 0.18 * cm))
            image_path = ROOT / entry["image"] if entry["image"] else None
            if image_path and image_path.exists():
                story.append(fit_image(image_path))
                story.append(Paragraph("图片来源：对应项目的官方网站、官方应用商店、官方账号、GitHub 或中立资料页面", styles["CaptionCN"]))
            story.append(Paragraph(markdown_inline(entry["description"]), styles["BodyCN"]))
            if entry["fields"]:
                story.append(details_table(entry["fields"]))
            story.append(Spacer(1, 0.65 * cm))

    doc.build(story, onFirstPage=page_chrome, onLaterPages=page_chrome)
    print(f"{OUTPUT} ({len(all_entries)} entries)")


if __name__ == "__main__":
    build_pdf()