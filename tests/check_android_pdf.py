from pathlib import Path

import pdfplumber
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
pdf_path = root / "output" / "pdf" / "MON-Android-App-Recommendations.pdf"
expected = ["LocalSend", "MT 管理器", "Via 浏览器", "LX Music（洛雪音乐）", "Shizuku", "GKD", "清浊", "Scene"]

if not pdf_path.exists():
    raise SystemExit(f"PDF 不存在：{pdf_path}")
if pdf_path.stat().st_size < 250_000:
    raise SystemExit("PDF 文件异常偏小，可能没有嵌入软件图片。")

reader = PdfReader(str(pdf_path))
if len(reader.pages) != len(expected) + 1:
    raise SystemExit(f"PDF 应为 {len(expected) + 1} 页，实际为 {len(reader.pages)} 页。")
if (reader.metadata.title or "") != "MON 安卓软件推荐":
    raise SystemExit("PDF 标题元数据不正确。")

with pdfplumber.open(pdf_path) as pdf:
    texts = [(page.extract_text() or "").strip() for page in pdf.pages]
    if any(not text for text in texts):
        raise SystemExit("PDF 中存在空白页。")
    if "应用索引" not in texts[0]:
        raise SystemExit("PDF 第一页应直接显示应用索引。")
    combined = "\n".join(texts)
    missing = [name for name in expected if name not in combined]
    if missing:
        raise SystemExit("PDF 缺少应用：" + ", ".join(missing))
    image_counts = [len(page.images) for page in pdf.pages]
    if any(count != 1 for count in image_counts[1:]):
        raise SystemExit(f"应用页图片数量异常：{image_counts[1:]}")

print(f"PDF 检查通过：{len(reader.pages)} 页、无封面、{len(expected)} 个带图应用页。")