"""Compile the maintained ElegantBook .tex source into the single Chinese PDF.

The TeX file is the editable PDF source. This script never regenerates it from
Markdown, so hand-tuned layout and the user's ElegantBook template are retained.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "ElegantBook-4.5"
TEX_SOURCE = TEMPLATE_DIR / "MON-Tool-Recommendations.tex"
CLASS_FILE = TEMPLATE_DIR / "elegantbook.cls"
README = ROOT / "README.md"
BUILD_DIR = ROOT / "tmp" / "pdfs" / "elegantbook"
OUTPUT = ROOT / "output" / "pdf" / "MON-Tool-Recommendations.pdf"


def validate_source() -> int:
    if not CLASS_FILE.exists() or not TEX_SOURCE.exists():
        raise SystemExit("ElegantBook 类文件或 MON-Tool-Recommendations.tex 不存在。")
    source = TEX_SOURCE.read_text(encoding="utf-8")
    if r"\documentclass[" not in source or r"]{elegantbook}" not in source:
        raise SystemExit("PDF 必须直接使用 ElegantBook-4.5/elegantbook.cls 编译。")
    if r"\frontmatter" not in source or r"\mainmatter" not in source:
        raise SystemExit("TeX 缺少 ElegantBook 书籍正文结构。")
    if r"\maketitle" not in source or r"\tableofcontents" not in source:
        raise SystemExit("TeX 必须使用 ElegantBook 原生封面和目录。")

    readme_names = re.findall(r"^#### (.+)$", README.read_text(encoding="utf-8"), re.MULTILINE)
    tex_names = re.findall(r"^\s*\\hypertarget\{entry-\d+\}\{\}\\section\[[^\n]+?\]\{(.+)\}$", source, re.MULTILINE)
    if tex_names != readme_names:
        raise SystemExit("TeX 与中文 README 的条目或顺序不一致；请同步编辑模板 .tex。")
    if not tex_names:
        raise SystemExit("TeX 中没有找到推荐条目。")
    for image in re.findall(r"\\includegraphics\[[^]]*\]\{([^}]+)\}", source):
        if not (TEMPLATE_DIR / image).exists():
            raise SystemExit(f"TeX 引用的图片不存在：{image}")
    return len(tex_names)


def run_xelatex() -> None:
    count = validate_source()
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    command = [
        "xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
        f"-output-directory={BUILD_DIR}", TEX_SOURCE.name,
    ]
    for pass_number in (1, 2):
        result = subprocess.run(
            command, cwd=TEMPLATE_DIR, text=True, encoding="utf-8",
            errors="replace", capture_output=True,
        )
        if result.returncode:
            print(result.stdout[-12000:])
            print(result.stderr[-4000:])
            raise SystemExit(f"XeLaTeX 第 {pass_number} 次编译失败。")
    built_pdf = BUILD_DIR / "MON-Tool-Recommendations.pdf"
    if not built_pdf.exists():
        raise SystemExit("XeLaTeX 未生成预期 PDF。")
    log_text = (BUILD_DIR / "MON-Tool-Recommendations.log").read_text(encoding="utf-8", errors="replace")
    serious = [line for line in log_text.splitlines() if "Undefined control sequence" in line or "Missing character" in line]
    if serious:
        raise SystemExit("LaTeX 日志有严重字体或命令错误：\n" + "\n".join(serious[:20]))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(built_pdf, OUTPUT)
    print(f"{OUTPUT} (ElegantBook 4.5 / XeLaTeX, {count} entries)")


if __name__ == "__main__":
    run_xelatex()
