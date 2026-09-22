from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
OUTPUT = ROOT / "output" / "pdf" / "MON-Tool-Recommendations.pdf"
BUILD_DIR = ROOT / "tmp" / "pdfs" / "elegantbook"
TEX_SOURCE = BUILD_DIR / "MON-Tool-Recommendations.tex"
TEMPLATE_CLASS = ROOT / "templates" / "elegantbook" / "elegantbook.cls"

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

LATEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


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


def latex_escape(text: str) -> str:
    return "".join(LATEX_ESCAPES.get(char, char) for char in text)


def latex_url(url: str) -> str:
    return (url.replace("\\", "/").replace("%", r"\%").replace("#", r"\#")
            .replace("_", r"\_").replace("&", r"\&").replace("{", r"\{").replace("}", r"\}"))


def markdown_inline(text: str) -> str:
    parts = []
    cursor = 0
    for match in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", text):
        parts.append(latex_escape(text[cursor:match.start()]))
        parts.append(r"\href{" + latex_url(match.group(2)) + "}{" + latex_escape(match.group(1)) + "}")
        cursor = match.end()
    parts.append(latex_escape(text[cursor:]))
    return "".join(parts)


def directory_lines(groups) -> list[str]:
    lines = []
    for category, entries in groups:
        lines.append(r"\par\noindent\textcolor{structurecolor}{\bfseries " + latex_escape(category) + f"（{len(entries)} 项）" + r"}\par")
        for entry in entries:
            number = entry["number"]
            name = latex_escape(entry["name"])
            purpose = latex_escape(PURPOSES[entry["name"]])
            lines.append(rf"\noindent\hyperlink{{entry-{number:03d}}}{{\textbf{{{number:02d}\quad {name}}}}}\quad --\quad {purpose}\par")
        lines.append(r"\vspace{0.35em}")
    return lines


def entry_lines(entry) -> list[str]:
    number = entry["number"]
    name = latex_escape(entry["name"])
    need_lines = 18 + len(entry["fields"])
    lines = [rf"\Needspace{{{need_lines}\baselineskip}}", rf"\hypertarget{{entry-{number:03d}}}{{}}\section{{{name}}}"]
    if entry["image"]:
        image_path = (ROOT / entry["image"]).relative_to(ROOT).as_posix()
        lines.extend([
            r"\begin{center}",
            rf"\includegraphics[width=0.72\textwidth,height=4.8cm,keepaspectratio]{{{image_path}}}",
            r"\par{\scriptsize\color{gray}图片来源：对应项目的官方网站、官方应用商店、官方账号、GitHub 或中立资料页面}",
            r"\end{center}",
        ])
    lines.append(markdown_inline(entry["description"]))
    lines.append(r"\begin{toolinfo}")
    lines.append(r"\begin{description}[style=multiline,leftmargin=2.65cm,labelwidth=2.15cm,labelsep=0.3cm,itemsep=0.2em,parsep=0pt,topsep=0pt]")
    for label, value in entry["fields"]:
        lines.append(r"\item[" + latex_escape(label) + "] " + markdown_inline(value))
    lines.extend([r"\end{description}", r"\end{toolinfo}", r"\vspace{0.8em}"])
    return lines


def make_tex(groups) -> str:
    all_entries = [entry for _, entries in groups for entry in entries]
    for number, entry in enumerate(all_entries, 1):
        entry["number"] = number

    lines = [
        r"\documentclass[lang=cn,newtx,10pt,scheme=chinese,color=blue,titlestyle=hang,openany]{templates/elegantbook/elegantbook}",
        r"\usepackage{needspace}",
        r"\usepackage{tikz}",
        r"\usepackage{tabularx}",
        r"\usepackage{enumitem}",
        r"\hypersetup{pdftitle={MON 常用工具完整推荐},pdfauthor={MON},pdfsubject={电脑软件、浏览器插件、安卓软件与网站的功能、优点和使用入口},colorlinks=true,linkcolor=structurecolor,urlcolor=structurecolor}",
        r"\urlstyle{same}",
        r"\setlength{\parindent}{2em}",
        r"\setlength{\parskip}{0.18em}",
        r"\newtcolorbox{toolinfo}{enhanced,colback=structurecolor!3,colframe=structurecolor!40,boxrule=0.45pt,arc=1.2mm,left=2mm,right=2mm,top=1.2mm,bottom=1.2mm,before skip=0.4em,after skip=0.4em}",
        r"\begin{document}",
        r"\hypersetup{pageanchor=false}",
        r"\begin{titlepage}",
        r"\thispagestyle{empty}",
        r"\begin{tikzpicture}[remember picture,overlay]",
        r"\clip (current page.south west) rectangle (current page.north east);",
        r"\node[inner sep=0pt] at (current page.center) {\includegraphics[width=\paperwidth]{assets/cover/mon-tools-cover.jpg}};",
        r"\fill[black,opacity=0.72] (current page.south west) rectangle ([yshift=5.25cm]current page.south east);",
        r"\node[anchor=west,text=white,font=\fontsize{25}{31}\selectfont\bfseries] at ([xshift=1.55cm,yshift=3.25cm]current page.south west) {MON 常用工具推荐};",
        r"\node[anchor=west,text=white,font=\fontsize{10.5}{14}\selectfont] at ([xshift=1.58cm,yshift=2.35cm]current page.south west) {电脑软件 \textperiodcentered\ 浏览器插件 \textperiodcentered\ 安卓软件 \textperiodcentered\ 网站};",
        r"\node[anchor=west,text=white!78,font=\fontsize{7.2}{10}\selectfont] at ([xshift=1.58cm,yshift=1.35cm]current page.south west) {封面图片由用户提供，原图署名信息保留};",
        r"\end{tikzpicture}",
        r"\null",
        r"\end{titlepage}",
        r"\hypersetup{pageanchor=true}",
        r"\frontmatter",
        r"\thispagestyle{plain}",
        r"\begin{center}{\Huge\bfseries\color{structurecolor}目录}\end{center}",
        r"\vspace{0.2em}",
        r"\begingroup\fontsize{6.55}{7.75}\selectfont\setlength{\parskip}{0pt}\sloppy",
    ]
    lines.extend(directory_lines(groups))
    lines.extend([
        r"\vspace{0.35em}",
        r"\noindent 点击名称可跳转到对应条目。笔者只推荐应用较为广泛、适合多数用户的项目；高度专门化、仅服务少数场景的软件与网站不纳入本清单。",
        r"\endgroup",
        r"\clearpage",
        r"\mainmatter",
    ])
    for category, entries in groups:
        lines.append(r"\chapter{" + latex_escape(category) + "}")
        for entry in entries:
            lines.extend(entry_lines(entry))
    lines.append(r"\end{document}")
    return "\n".join(lines) + "\n"


def run_xelatex() -> None:
    if not TEMPLATE_CLASS.exists():
        raise SystemExit(f"ElegantBook 模板类文件不存在：{TEMPLATE_CLASS}")
    groups = parse_groups(README)
    if sum(len(entries) for _, entries in groups) != 50:
        raise SystemExit("README.md 条目数量不是 50，停止生成。")
    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    BUILD_DIR.mkdir(parents=True)
    TEX_SOURCE.write_text(make_tex(groups), encoding="utf-8")
    command = [
        "xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
        f"-output-directory={BUILD_DIR}", str(TEX_SOURCE),
    ]
    for pass_number in (1, 2):
        result = subprocess.run(command, cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True)
        if result.returncode:
            print(result.stdout[-12000:])
            print(result.stderr[-4000:])
            raise SystemExit(f"XeLaTeX 第 {pass_number} 次编译失败。")
    built_pdf = BUILD_DIR / "MON-Tool-Recommendations.pdf"
    if not built_pdf.exists():
        raise SystemExit("XeLaTeX 未生成预期 PDF。")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(built_pdf, OUTPUT)
    log_text = (BUILD_DIR / "MON-Tool-Recommendations.log").read_text(encoding="utf-8", errors="replace")
    serious = [line for line in log_text.splitlines() if "Undefined control sequence" in line or "Missing character" in line]
    if serious:
        raise SystemExit("LaTeX 日志包含严重字体或命令错误：\n" + "\n".join(serious[:20]))
    print(f"{OUTPUT} (ElegantBook 4.5 / XeLaTeX, 50 entries)")


if __name__ == "__main__":
    run_xelatex()