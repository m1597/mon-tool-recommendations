from pathlib import Path

import pdfplumber
from PIL import Image
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
pdf_dir = root / "output" / "pdf"
pdf_path = pdf_dir / "MON-Tool-Recommendations.pdf"
cover_path = root / "assets" / "cover" / "mon-tools-cover.jpg"
template_cover_path = root / "assets" / "cover" / "mon-tools-template-cover.jpg"
tex_path = root / "ElegantBook-4.5" / "MON-Tool-Recommendations.tex"
template_class = root / "ElegantBook-4.5" / "elegantbook.cls"
expected_groups = {
    "电脑软件": ["OBS Studio", "Bandicam", "Snipaste", "Typora", "Easy PDF", "STranslate", "Serpent", "draw.io", "Watt Toolkit", "CC Switch", "ChatGPT（Codex）", "ZCode", "Geek Uninstaller", "HiBit Uninstaller", "DeskBox", "TranslucentTB", "Escrcpy", "Everything", "QuickLook", "PowerToys", "WizTree", "火绒安全软件", "DeepSeek Harness", "Clash Verge Rev", "Neat Download Manager", "Internet Download Manager", "qBittorrent", "SakuraFrp 启动器", "foobar2000", "Honeyview", "PotPlayer", "Spotify", "Kazumi", "Lossless Scaling"],
    "浏览器插件": ["AdGuard 广告拦截器", "篡改猴（Tampermonkey）", "青柠起始页", "浮图秀（PhotoShow）", "扩展管理器（Extension Manager）", "NeatDownloadManager Extension", "IDM Integration Module"],
    "安卓软件": ["LocalSend", "MT 管理器", "Via 浏览器", "LX Music（洛雪音乐）", "Shizuku", "GKD", "清浊", "Scene"],
    "网站": ["Nexus Mods", "GameBanana", "GitHub", "Z-Library"],
}
expected = [name for names in expected_groups.values() for name in names]
pdfs = list(pdf_dir.glob("*.pdf"))
if pdfs != [pdf_path]:
    raise SystemExit("output/pdf 应只包含一个总 PDF，实际为：" + ", ".join(path.name for path in pdfs))
if not cover_path.exists():
    raise SystemExit("PDF 封面图片不存在。")
if not template_cover_path.exists():
    raise SystemExit("ElegantBook 横幅封面图片不存在。")
if not template_class.exists() or "ProvidesClass{elegantbook}" not in template_class.read_text(encoding="utf-8", errors="ignore"):
    raise SystemExit("ElegantBook 模板类文件缺失或无效。")
with Image.open(cover_path) as cover:
    if cover.width < 700 or cover.height < 1000:
        raise SystemExit("PDF 封面图片分辨率异常偏低。")
with Image.open(template_cover_path) as cover:
    if cover.width < 700 or not 1.2 < cover.width / cover.height < 1.3:
        raise SystemExit("ElegantBook 横幅封面图片尺寸或比例异常。")
source = tex_path.read_text(encoding="utf-8")
if r"\maketitle" not in source or r"\tableofcontents" not in source:
    raise SystemExit("PDF 源文件未使用模板原生封面与目录。")
if pdf_path.stat().st_size < 5_000_000:
    raise SystemExit("总 PDF 文件异常偏小，可能没有完整嵌入图片。")
reader = PdfReader(str(pdf_path))
if not 20 <= len(reader.pages) < 45:
    raise SystemExit(f"PDF 页数应体现连续排版且保持可读，实际为 {len(reader.pages)} 页。")
if (reader.metadata.title or "") != "MON 常用工具完整推荐":
    raise SystemExit("PDF 标题元数据不正确。")
if (reader.metadata.get("/Keywords") or "") != "ElegantBook" or "LaTeX" not in (reader.metadata.get("/Creator") or ""):
    raise SystemExit("PDF 不是由 ElegantBook/XeLaTeX 模板生成的。")
internal_links = 0
for page in reader.pages:
    for reference in page.get("/Annots", []):
        annotation = reference.get_object()
        action = annotation.get("/A")
        if annotation.get("/Subtype") == "/Link" and (annotation.get("/Dest") is not None or (action and action.get("/S") == "/GoTo")):
            internal_links += 1
if internal_links < len(expected):
    raise SystemExit(f"目录内部超链接不足：应至少 {len(expected)} 个，实际为 {internal_links} 个。")
with pdfplumber.open(pdf_path) as pdf:
    texts = [(page.extract_text() or "").strip() for page in pdf.pages]
    if "MON 常用工具推荐" not in texts[0]:
        raise SystemExit("PDF 第一页缺少封面标题。")
    if len(pdf.pages[0].images) != 1:
        raise SystemExit("PDF 第一页应包含一张封面图。")
    cover_image = pdf.pages[0].images[0]
    if cover_image["x0"] > 1 or pdf.pages[0].width - cover_image["x1"] > 1 or cover_image["top"] > 1:
        raise SystemExit("模板封面横幅未从页面顶端铺满整页宽度。")
    body_start = next((index for index, page in enumerate(pdf.pages[1:], 1) if page.images), None)
    if body_start is None or body_start < 3:
        raise SystemExit("模板目录页数异常，或正文图片缺失。")
    directory_text = "\n".join(texts[1:body_start])
    if "目录" not in texts[1] or "超链接目录" in directory_text:
        raise SystemExit("PDF 缺少模板原生目录标题。")
    for group in ("电脑软件", "浏览器插件", "安卓软件", "网站"):
        if group not in directory_text:
            raise SystemExit(f"PDF 目录缺少分组：{group}")
    normalize = lambda value: "".join(value.split())
    normalized_directory = normalize(directory_text)
    missing_directory_entries = [name for name in expected if normalize(name) not in normalized_directory]
    if missing_directory_entries:
        raise SystemExit("PDF 目录缺少条目：" + ", ".join(missing_directory_entries))
    if "应用较为广泛" not in directory_text or "专门化" not in directory_text:
        raise SystemExit("PDF 目录缺少选录范围说明。")
    if "电脑软件" not in texts[body_start] or "OBS Studio" not in texts[body_start]:
        raise SystemExit("目录之后应直接开始电脑软件正文。")
    if any(not text for text in texts):
        raise SystemExit("PDF 中存在没有可提取文字的页面。")
    combined = normalize("\n".join(texts))
    missing = [name for name in expected if normalize(name) not in combined]
    if missing:
        raise SystemExit("PDF 缺少条目：" + ", ".join(missing))
    if "未授权破解版本" not in combined:
        raise SystemExit("PDF 缺少付费软件与授权使用声明。")
    for removed in ("福昕PDF阅读器", "BilibiliEvolved", "bilibiliPro", "下载视频小助手"):
        if removed in combined:
            raise SystemExit(f"PDF 仍有已删除条目：{removed}")
    image_total = sum(len(page.images) for page in pdf.pages)
    if image_total < len(expected) + 1:
        raise SystemExit(f"PDF 图片数量不足：应至少 {len(expected) + 1} 张，实际为 {image_total} 张。")
print(f"PDF 检查通过：仅 1 个文件、封面正常、{len(reader.pages)} 页、{internal_links} 个目录内部链接、53 个条目连续排版。")
