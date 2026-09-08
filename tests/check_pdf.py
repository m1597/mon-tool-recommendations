from pathlib import Path

import pdfplumber
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
pdf_dir = root / "output" / "pdf"
pdf_path = pdf_dir / "MON-Tool-Recommendations.pdf"
expected_groups = {
    "电脑软件": ["OBS Studio", "Bandicam", "Typora", "Foxit PDF Reader", "Serpent", "draw.io", "Watt Toolkit", "CC Switch", "ChatGPT（Codex）", "Geek Uninstaller", "DeskBox", "Escrcpy", "Everything", "PowerToys", "WizTree", "火绒安全软件", "DeepSeek Harness", "Clash Verge Rev", "Neat Download Manager", "Internet Download Manager", "qBittorrent", "SakuraFrp 启动器", "foobar2000", "Honeyview", "PotPlayer", "Spotify", "Kazumi", "Lossless Scaling"],
    "浏览器插件": ["AdGuard 广告拦截器", "篡改猴（Tampermonkey）", "青柠起始页", "浮图秀（PhotoShow）", "扩展管理器（Extension Manager）", "NeatDownloadManager Extension", "IDM Integration Module", "Bilibili Evolved", "bilibili Pro", "下载视频小助手"],
    "安卓软件": ["LocalSend", "MT 管理器", "Via 浏览器", "LX Music（洛雪音乐）", "Shizuku", "GKD", "清浊", "Scene"],
    "网站": ["Nexus Mods", "GameBanana", "GitHub", "Z-Library"],
}
expected = [name for names in expected_groups.values() for name in names]
pdfs = list(pdf_dir.glob("*.pdf"))
if pdfs != [pdf_path]:
    raise SystemExit("output/pdf 应只包含一个总 PDF，实际为：" + ", ".join(path.name for path in pdfs))
if pdf_path.stat().st_size < 5_000_000:
    raise SystemExit("总 PDF 文件异常偏小，可能没有完整嵌入图片。")
reader = PdfReader(str(pdf_path))
expected_pages = len(expected) + 2
if len(reader.pages) != expected_pages:
    raise SystemExit(f"总 PDF 应为 {expected_pages} 页，实际为 {len(reader.pages)} 页。")
if (reader.metadata.title or "") != "MON 常用工具完整推荐":
    raise SystemExit("PDF 标题元数据不正确。")
with pdfplumber.open(pdf_path) as pdf:
    texts = [(page.extract_text() or "").strip() for page in pdf.pages]
    if any(not text for text in texts):
        raise SystemExit("PDF 中存在空白页。")
    if "总索引" not in texts[0] or "电脑软件" not in texts[0]:
        raise SystemExit("PDF 第一页应直接显示电脑软件总索引。")
    if "选录原则" not in texts[0] or "应用较为广泛" not in texts[0] or "专门化" not in texts[0]:
        raise SystemExit("PDF 第一页缺少选录范围说明。")
    for group in ("浏览器插件", "安卓软件", "网站"):
        if group not in texts[1]:
            raise SystemExit(f"PDF 第二页缺少分组索引：{group}")
    combined = "\n".join(texts)
    missing = [name for name in expected if name not in combined]
    if missing:
        raise SystemExit("PDF 缺少条目：" + ", ".join(missing))
    image_counts = [len(page.images) for page in pdf.pages]
    if any(count != 1 for count in image_counts[2:]):
        raise SystemExit(f"条目页图片数量异常：{image_counts[2:]}")
print(f"PDF 检查通过：仅 1 个文件、{len(reader.pages)} 页、4 个组、{len(expected)} 个带图条目页。")