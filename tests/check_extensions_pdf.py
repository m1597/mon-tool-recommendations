from pathlib import Path

import pdfplumber
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
pdf_path = root / "output" / "pdf" / "MON-Browser-Extension-Recommendations.pdf"
expected = [
    "AdGuard 广告拦截器", "篡改猴（Tampermonkey）", "青柠起始页",
    "浮图秀（PhotoShow）", "扩展管理器（Extension Manager）",
    "NeatDownloadManager Extension", "IDM Integration Module",
    "Bilibili Evolved", "bilibili Pro", "下载视频小助手",
]

if not pdf_path.exists():
    raise SystemExit(f"PDF 不存在：{pdf_path}")
if pdf_path.stat().st_size < 300_000:
    raise SystemExit("PDF 文件异常偏小，可能没有嵌入扩展图片。")

reader = PdfReader(str(pdf_path))
if len(reader.pages) != len(expected) + 2:
    raise SystemExit(f"PDF 应为 {len(expected) + 2} 页，实际为 {len(reader.pages)} 页。")
if (reader.metadata.title or "") != "MON 浏览器扩展推荐":
    raise SystemExit("PDF 标题元数据不正确。")

with pdfplumber.open(pdf_path) as pdf:
    texts = [(page.extract_text() or "").strip() for page in pdf.pages]
    if any(not text for text in texts):
        raise SystemExit("PDF 中存在空白页。")
    combined = "\n".join(texts)
    if "扩展索引" not in texts[1] or "10" not in texts[0]:
        raise SystemExit("PDF 封面数量或扩展索引不正确。")
    missing = [name for name in expected if name not in combined]
    if missing:
        raise SystemExit("PDF 缺少扩展：" + ", ".join(missing))
    image_counts = [len(page.images) for page in pdf.pages]
    if any(count != 1 for count in image_counts[2:]):
        raise SystemExit(f"扩展页图片数量异常：{image_counts[2:]}")

print(f"PDF 检查通过：{len(reader.pages)} 页、{len(expected)} 个扩展、每个扩展页均有图片。")