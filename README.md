# MON 常用工具推荐

[简体中文](README.md) | [English](README.en.md)

[下载完整图文 PDF](output/pdf/MON-Tool-Recommendations.pdf)

> 配图来自对应项目的官方网站、官方应用商店、官方账号、GitHub 或中立资料页面，仅用于展示界面与产品特点。

这里整理了我日常使用并愿意推荐的 53 个项目，分为电脑软件、浏览器插件、安卓软件和网站四组。每个条目都包含介绍、主要功能、优点和官方入口；开源项目还会列出 GitHub 仓库。

## 目录

1. [电脑软件](#电脑软件)（34 项）
2. [浏览器插件](#浏览器插件)（7 项）
3. [安卓软件](#安卓软件)（8 项）
4. [网站](#网站)（4 项）

> 选录原则：笔者只推荐应用较为广泛、适合多数用户的软件、浏览器插件、安卓应用和网站；高度专门化、仅服务少数场景的软件与网站不纳入本清单。

> 请优先使用官方网站、官方应用商店或项目仓库。涉及代理、下载、流媒体、模组、无障碍、ADB、Shizuku、Root、系统调优和数字内容获取时，请遵守当地法律、服务条款与内容授权，并在高风险操作前备份重要数据。

> 付费说明：部分推荐软件需要购买许可，想先体验可使用官方试用版、免费版或教育优惠。“学习版”仅指获得授权的试用与学习用途，不推荐未授权破解版本。

## 电脑软件

### OBS Studio

![OBS Studio interface](assets/software/obs-studio.png)

OBS Studio 是一款免费、开源、跨平台的录屏与直播软件，适合游戏直播、课程录制、会议演示和多机位内容制作。

- **功能：** 场景与来源组合、窗口/屏幕/游戏采集、摄像头与音频混流、直播、本地录制、滤镜、转场和插件扩展。
- **优点：** 免费无水印；配置自由度高；支持 Windows、macOS 和 Linux；社区与插件生态成熟。
- **官网：** [obsproject.com](https://obsproject.com/)
- **GitHub：** [obsproject/obs-studio](https://github.com/obsproject/obs-studio)

### Bandicam

![Bandicam interface](assets/software/bandicam.png)

Bandicam 是偏重 Windows 游戏和桌面录制的商业录屏工具，适合希望快速得到高质量成片的用户。

- **功能：** 屏幕区域、游戏、摄像头和外接设备录制，麦克风混音、实时绘制、鼠标效果、定时录制和截图。
- **优点：** 上手门槛低；硬件编码支持完善；录制时即可压缩视频，能较好地兼顾画质、性能和文件体积。
- **官网：** [bandicam.com](https://www.bandicam.com/)

### Snipaste

![Snipaste 界面](assets/software/snipaste.jpg)

Snipaste 是一款以截图和贴图为核心的桌面工具，适合整理参考资料、标注问题和临时对照内容。

- **功能：** 区域截图、像素级选区、取色、箭头与文字标注，以及将图片、文字或剪贴板内容贴为置顶浮窗。
- **优点：** 操作快捷；贴图可调整大小与透明度；个人使用免费；提供 Windows、macOS 和 Linux 版本，商用及高级功能请核对许可。
- **官网：** [snipaste.com](https://www.snipaste.com/)

### Typora

![Typora interface](assets/software/typora.png)

Typora 是一款专注写作体验的 Markdown 编辑器，用单窗口实时渲染代替传统的“源码 + 预览”双栏界面。

- **功能：** Markdown 实时预览、表格、代码块、数学公式、Mermaid 图表、大纲、文件树、主题以及多格式导出。
- **优点：** 界面干净、所见即所得；中文排版体验好；复杂 Markdown 元素编辑直观。
- **官网：** [typora.io](https://typora.io/)

### Easy PDF

![Easy PDF 界面](assets/software/easy-pdf.jpg)

Easy PDF 是 Microsoft Store 上架的 Windows PDF 阅读应用，开发者为 MilesChing，并非微软自行开发的软件。

- **功能：** PDF 阅读、全文搜索、书签、打印、表单填写，以及高亮、下划线、删除线和手写批注。
- **优点：** WinUI 界面简洁；针对大文件阅读和流畅滚动优化；常用阅读与标注功能集中。具体收费和功能以商店当前页面为准。
- **官网：** [Microsoft Store：Easy PDF](https://apps.microsoft.com/detail/9p02klsbznmn)

### STranslate

![STranslate 官方界面](assets/software/stranslate.png)

STranslate 是面向 Windows 的开源翻译与 OCR 工具，适合在阅读外文资料时快速查词、翻译或提取图片文字。

- **功能：** 划词、截图和剪贴板翻译，OCR 文字识别，多翻译源对比、快捷键和插件扩展。
- **优点：** 即开即用、用完即走；可自选翻译服务；界面轻巧；支持通过插件扩展识别与翻译能力。
- **官网：** [stranslate.zggsong.com](https://stranslate.zggsong.com/)
- **GitHub：** [STranslate/STranslate](https://github.com/STranslate/STranslate)

### Serpent

![Serpent interface](assets/software/serpent.png)

Serpent 是面向游戏美术、影视后期和平面/动态图形设计师的开源跨平台数字资产管理软件。

- **功能：** 管理图像、视频、音频、3D 模型和文本资产，支持标签、评分、描述、合集、快速筛选、AI 分析、WebDAV 同步、插件、脚本与 MCP 控制。
- **优点：** 能在一个本地资料库中整理多种创作素材；搜索和预览直观；可打开 Eagle、Billfish 资源库；自动化与扩展能力丰富。
- **官网：** [serpent.dolag.work](https://serpent.dolag.work/)
- **GitHub：** [dolag233/Serpent](https://github.com/dolag233/Serpent)

### draw.io（diagrams.net）

![draw.io interface](assets/software/drawio.png)

draw.io（diagrams.net）是一款免费、开源的流程图和图表绘制工具，可在网页中使用，也有跨平台桌面版。

- **功能：** 绘制流程图、架构图、网络拓扑、UML、思维导图和组织结构图，支持模板、图形库、图层、连接线以及 PNG、SVG、PDF 等格式导入导出。
- **优点：** 免费且无需注册即可使用；图形库丰富；文件可保存在本地或常见云盘；桌面版可离线工作。
- **官网：** [drawio.com](https://www.drawio.com/)
- **GitHub：** [jgraph/drawio-desktop](https://github.com/jgraph/drawio-desktop)

### Watt Toolkit

![Watt Toolkit interface](assets/software/watt-toolkit.png)

Watt Toolkit（原 Steam++）是一款免费、开源、跨平台的多功能游戏工具箱，主要服务于 Steam 等游戏平台用户。

- **功能：** 网络加速、Steam 账号切换、本地令牌管理、游戏库存与成就管理、ASF 集成以及常用游戏平台工具。
- **优点：** 常用 Steam 辅助能力集中在一个应用中；界面适合中文用户；支持 Windows、macOS、Linux 和移动端；社区持续维护。
- **官网：** [steampp.net](https://steampp.net/)
- **GitHub：** [BeyondDimension/SteamTools](https://github.com/BeyondDimension/SteamTools)

### CC Switch

![CC Switch interface](assets/software/cc-switch.png)

CC Switch 是开源的跨平台 AI 编程工具配置管理器，可集中管理 Claude Code、Codex、Gemini CLI、OpenCode 等客户端的服务商和模型配置。

- **功能：** 添加与切换服务商、管理 API 地址与模型、同步 MCP 配置、管理提示词和技能，并支持配置导入导出与备份。
- **优点：** 免去手动编辑多个配置文件；一个界面覆盖多种 AI 编程客户端；切换快速；支持 Windows、macOS 和 Linux。
- **官网：** [ccswitch.io](https://ccswitch.io/)
- **GitHub：** [Hortus-Edenensis/cc-switch](https://github.com/Hortus-Edenensis/cc-switch)

### ChatGPT（Codex）

![ChatGPT Codex interface](assets/software/chatgpt-codex.png)

ChatGPT 桌面应用把对话、项目和 Codex 编程智能体放在同一个工作空间中，适合处理代码、文档和长时间运行的任务。

- **功能：** 读取和修改项目文件、运行命令与测试、浏览网页、操作受支持的桌面工具、生成文档和图像、并行处理项目以及安排定时任务。
- **优点：** 可从需求直接推进到可验证的成果；能保留项目上下文；内置 Git 工作流和审查能力；桌面端便于集中查看任务与产物。
- **官网：** [ChatGPT 桌面应用](https://learn.chatgpt.com/docs/app)
- **GitHub：** [openai/codex](https://github.com/openai/codex)（开源 Codex CLI）

### ZCode

![ZCode 界面](assets/software/zcode.png)

ZCode 是智谱 Z.ai 的开源 AI 编程工作台，提供桌面、浏览器和终端入口，面向代码理解、修改与任务协作。

- **功能：** 在项目中运行编程 Agent、浏览和修改代码、使用终端工具，并通过桌面端、Web 界面或 CLI 管理工作流。
- **优点：** 多种入口共用同一编程工作流；项目和 Agent 运行时源码公开；适合希望自定义 AI 编程环境的开发者。
- **官网：** [zcode.z.ai](https://zcode.z.ai/)
- **GitHub：** [zai-org/ZCode](https://github.com/zai-org/ZCode)

### Geek Uninstaller

![Geek Uninstaller interface](assets/software/geek-uninstaller.png)

Geek Uninstaller 是一款轻量的 Windows 软件卸载工具，主要用于移除普通程序、商店应用和残留项目。

- **功能：** 常规卸载、残留扫描、强制删除损坏的卸载项、注册表/安装目录定位和软件列表导出。
- **优点：** 单文件便携、无需安装；启动和扫描速度快；比系统自带入口更方便处理残留和异常条目。
- **官网：** [geekuninstaller.com](https://geekuninstaller.com/)

### HiBit Uninstaller

![HiBit Uninstaller 界面](assets/software/hibit-uninstaller.jpg)

HiBit Uninstaller 是 Windows 软件卸载和维护工具，适合批量清理程序及其卸载后的残留。

- **功能：** 常规、批量与强制卸载，扫描残留文件和注册表项，并管理启动项、商店应用与浏览器扩展等。
- **优点：** 将多种卸载和维护操作放在同一界面；支持便携使用；处理难卸载的软件较方便。
- **官网：** [HiBit 官方网站](https://www.hibitsoft.ir/Uninstaller.html)

### DeskBox

![DeskBox interface](assets/software/deskbox.png)

DeskBox 是一款免费、开源的 Windows 桌面整理工具，用原生风格小组件管理真实文件夹和常用信息。

- **功能：** 桌面文件分区与自动整理、文件夹映射、文件堆叠、待办事项、快速笔记、搜索、天气和音乐控制。
- **优点：** 文件仍保存在普通文件夹中；WinUI 3 界面与 Windows 风格协调；本地优先；支持 x64 与 ARM64。
- **官网：** [deskbox.fun](https://deskbox.fun/)
- **GitHub：** [Tianyu199509/DeskBox](https://github.com/Tianyu199509/DeskBox)

### TranslucentTB

![TranslucentTB 效果](assets/software/translucenttb.png)

TranslucentTB 是开源的 Windows 任务栏外观工具，能让任务栏呈现透明、半透明或亚克力效果。

- **功能：** 调整任务栏颜色与透明度，并根据桌面窗口、最大化窗口、开始菜单或搜索界面切换不同外观。
- **优点：** 体积轻、资源占用低；外观规则可按状态细调；支持 Windows 10 和 11。
- **官网：** [TranslucentTB 官方网站](https://translucenttb.github.io/)
- **GitHub：** [TranslucentTB/TranslucentTB](https://github.com/TranslucentTB/TranslucentTB)

### Escrcpy

![Escrcpy interface](assets/software/escrcpy.png)

Escrcpy 是基于 scrcpy 的图形化 Android 设备管理工具，让用户通过电脑显示并控制手机。

- **功能：** USB 或无线 ADB 连接、低延迟投屏与控制、录屏和截图、多设备管理、文件/APK 操作、按键映射和自动化。
- **优点：** 将 scrcpy 的高性能能力包装成直观界面；跨平台；无需 Root；适合演示、测试和多设备管理。
- **官网：** [项目主页](https://github.com/viarotel-org/escrcpy)
- **GitHub：** [viarotel-org/escrcpy](https://github.com/viarotel-org/escrcpy)

### Everything

![Everything interface](assets/software/everything.png)

Everything 是 Windows 本地文件名搜索工具，通过快速建立索引实现近乎即时的文件和文件夹查找。

- **功能：** 文件名实时搜索、过滤与排序、高级搜索语法、正则表达式、书签和结果导出。
- **优点：** 索引建立快；搜索响应几乎即时；安装包小、资源占用低；很适合文件数量庞大的磁盘。
- **官网：** [voidtools.com](https://www.voidtools.com/)

### QuickLook

![QuickLook 界面](assets/software/quicklook.png)

QuickLook 是 QL-Win 开发的开源 Windows 文件预览工具，在资源管理器中选中文件后按空格即可快速查看内容。

- **功能：** 预览图片、视频、音频、PDF 和文本等文件；使用插件扩展格式支持；通过键盘快速开关预览窗。
- **优点：** 不必打开完整应用即可判断文件内容；操作接近 macOS 的“快速查看”；插件生态丰富。
- **官网：** [QuickLook 官方网站](https://quicklookapp.vercel.app/)
- **GitHub：** [QL-Win/QuickLook](https://github.com/QL-Win/QuickLook)

### PowerToys

![PowerToys interface](assets/software/powertoys.png)

Microsoft PowerToys 是微软维护的开源 Windows 增强工具合集，为系统补充大量效率功能。

- **功能：** FancyZones 窗口布局、快速启动、键盘映射、批量重命名、颜色拾取、文字提取、图片缩放和窗口置顶等。
- **优点：** 一个应用覆盖许多高频小需求；与 Windows 集成自然；模块可单独开关；由微软和社区持续维护。
- **官网：** [Microsoft Learn：PowerToys](https://learn.microsoft.com/windows/powertoys/)
- **GitHub：** [microsoft/PowerToys](https://github.com/microsoft/PowerToys)

### WizTree

![WizTree interface](assets/software/wiztree.png)

WizTree 是 Windows 磁盘空间分析器，可以快速找出占用空间最大的文件和目录。

- **功能：** 目录树和矩形树图、大小/数量排序、文件类型统计、搜索过滤、结果导出和清理辅助。
- **优点：** 扫描 NTFS 磁盘非常快；空间占用一目了然；有便携版；适合清理磁盘前快速定位大文件。
- **官网：** [diskanalyzer.com](https://diskanalyzer.com/)

### 火绒安全软件

![火绒安全软件 6.0 官方界面](assets/software/huorong.png)

火绒安全软件是一款面向 Windows 的终端安全工具，提供恶意程序防护、网络防护和实用系统工具。

- **功能：** 病毒与木马查杀、实时防护、网络防火墙、漏洞修复、启动项管理、垃圾清理和弹窗拦截。
- **优点：** 界面清爽；日常运行相对安静；安全防护与常用系统管理能力集中；规则选项较丰富。
- **官网：** [huorong.cn](https://www.huorong.cn/)

> 配图取自[火绒官方 6.0 产品说明](https://www.huorong.cn/document/info/productions/1655)。

### DeepSeek Harness

![DeepSeek Harness interface](assets/software/deepseek-harness.png)

DeepSeek Harness 是 DeepSeek 推出的本地优先、可扩展的开源 AI 编程智能体与 Agent 运行环境，目前处于开发者预览阶段。

- **功能：** 代码读写、Shell 与工具调用、网页检索、技能、子智能体、沙箱、会话追踪和插件化能力组合。
- **优点：** “一切皆插件”的架构便于替换和扩展；运行轨迹可记录、恢复、分叉与回放；支持多种运行模式。
- **官网：** [deepseek.com/harness](https://www.deepseek.com/harness/)
- **GitHub：** [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)

### Clash Verge Rev

![Clash Verge Rev interface](assets/software/clash-verge-rev.png)

Clash Verge Rev 是基于 Mihomo 内核和 Tauri 的开源跨平台代理客户端，是原 Clash Verge 的社区延续版本。

- **功能：** 订阅与配置管理、系统代理、TUN 模式、节点/规则编辑、配置合并与脚本增强、WebDAV 备份同步。
- **优点：** 支持 Windows、macOS 和 Linux；界面清晰；配置能力丰富；内置 Mihomo 并持续跟进社区功能。
- **官网：** [clashverge.dev](https://www.clashverge.dev/)
- **GitHub：** [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev)

### Neat Download Manager

![Neat Download Manager interface](assets/software/neat-download-manager.png)

Neat Download Manager 是面向 Windows 与 macOS 的免费下载管理器，强调轻量、多线程和浏览器接管。

- **功能：** HTTP/HTTPS/FTP 下载、动态分段、暂停和断点续传、分类、限速、代理、浏览器扩展和 HLS 合并。
- **优点：** 安装包小；界面简洁；免费且跨平台；能利用可用带宽，并可恢复因断网或崩溃中断的任务。
- **官网：** [neatdownloadmanager.com](https://neatdownloadmanager.com/)

### Internet Download Manager

![Internet Download Manager interface](assets/software/internet-download-manager.png)

Internet Download Manager（IDM）是 Windows 上成熟的商业下载管理器，以浏览器集成和稳定的分段下载著称。

- **功能：** 浏览器下载接管、动态文件分段、断点续传、批量任务、站点抓取、下载队列、计划任务和限速。
- **优点：** 浏览器兼容范围广；中断恢复能力强；队列和定时功能完整；各种下载场景的兼容性较好。
- **官网：** [internetdownloadmanager.com](https://www.internetdownloadmanager.com/)

### qBittorrent

![qBittorrent interface](assets/software/qbittorrent.png)

qBittorrent 是一款免费、开源、无广告的 BitTorrent 客户端，提供完整且跨平台的下载体验。

- **功能：** Torrent 与磁力链接、DHT/PEX/LSD、RSS 自动下载、带宽计划、优先级、搜索、种子制作和 Web UI。
- **优点：** 免费无广告；主要桌面平台体验一致；资源占用合理；高级网络和任务控制选项齐全。
- **官网：** [qbittorrent.org](https://www.qbittorrent.org/)
- **GitHub：** [qbittorrent/qBittorrent](https://github.com/qbittorrent/qBittorrent)

### SakuraFrp 启动器

![SakuraFrp 启动器 interface](assets/software/sakurafrp.png)

SakuraFrp 启动器是 SakuraFrp 内网穿透服务的客户端，可将内网游戏服务、网站或远程桌面映射到公网节点。

- **功能：** 隧道创建与启停、TCP/UDP/HTTP(S) 转发、开机自启、日志、远程管理和多平台/容器部署。
- **优点：** 中文面板和文档友好；无需公网 IP 即可发布内网服务；节点选择和隧道管理集中。
- **官网：** [natfrp.com](https://www.natfrp.com/)
- **GitHub：** [natfrp](https://github.com/natfrp)（含文档和部分平台项目；Windows 2.x 启动器源码已归档，3.x 核心不再开源）

### foobar2000

![foobar2000 interface](assets/software/foobar2000.png)

foobar2000 是一款以音频播放、媒体库管理和高度可定制著称的播放器，特别适合本地音乐收藏用户。

- **功能：** 主流音频格式、无缝播放、ReplayGain、标签编辑、CD 抓轨、格式转换、网络电台、DSP 和组件扩展。
- **优点：** 轻量稳定；对大型曲库和元数据管理友好；界面、快捷键和播放链可深度定制；插件生态丰富。
- **官网：** [foobar2000.org](https://www.foobar2000.org/)

### Honeyview

![Honeyview interface](assets/software/honeyview.png)

Honeyview 是 Bandisoft 推出的轻量图片浏览器，擅长快速浏览普通图片、动图和压缩包内的漫画图片。

- **功能：** 多格式看图、幻灯片、EXIF/GPS 信息、旋转与缩放、压缩包直接看图和漫画阅读模式。
- **优点：** 启动快、操作简单；无需解压即可连续看图；对漫画和批量图片浏览尤其方便。
- **官网：** [Bandisoft Honeyview](https://www.bandisoft.com/honeyview/)（已结束开发，官方后继产品为 BandiView）

### PotPlayer（64 位）

![PotPlayer（64 位） interface](assets/software/potplayer.png)

PotPlayer 是面向 Windows 的多媒体播放器，拥有广泛的格式支持和细致的播放参数设置。

- **功能：** 本地/网络音视频、内置解码器、硬件加速、字幕同步、播放列表、画面与声音处理、截图/录制和 360° 视频。
- **优点：** 格式兼容性强；高分辨率播放效率好；字幕和滤镜调节丰富；既能开箱即用，也能深度配置。
- **官网：** [potplayer.daum.net](https://potplayer.daum.net/)

### Spotify

![Spotify interface](assets/software/spotify.png)

Spotify 是跨平台流媒体音频服务，提供音乐、播客和部分市场的有声书内容。

- **功能：** 在线播放、歌单创建与协作、跨设备同步与控制、个性化推荐、Premium 离线下载和年度回顾。
- **优点：** 曲库覆盖广；推荐和歌单生态成熟；多种设备之间切换方便；社交分享体验完整。
- **官网：** [spotify.com](https://www.spotify.com/)

### Kazumi

![Kazumi interface](assets/software/kazumi.png)

Kazumi 是一款基于自定义规则的开源番剧采集与在线观看应用，由用户自行导入规则连接内容来源。

- **功能：** 番剧搜索与时间表、规则分享、多源播放、弹幕、追番、倍速、下载、DLNA 和 Anime4K 超分辨率。
- **优点：** 覆盖 Android、Windows、macOS、Linux 和 iOS；规则灵活；播放器功能完整；社区活跃。
- **官网：** [kazumi.app](https://kazumi.app/)
- **GitHub：** [Predidit/Kazumi](https://github.com/Predidit/Kazumi)

### Lossless Scaling

![Lossless Scaling interface](assets/software/lossless-scaling.png)

Lossless Scaling 是通过 Steam 提供的 Windows 图像缩放与帧生成工具，可用于缺少原生升频或插帧的游戏和窗口化应用。

- **功能：** LSFG 帧生成、LS1/FSR/NIS 缩放、整数缩放、Anime4K、游戏配置文件、自动触发和双 GPU 卸载。
- **优点：** 对老游戏、模拟器和锁帧游戏兼容性广；不要求游戏原生集成；可灵活平衡画质、负载与流畅度。
- **官网：** [Steam：Lossless Scaling](https://store.steampowered.com/app/993090/Lossless_Scaling/)

## 浏览器插件

这里整理了 7 款适合 Chrome、Edge 等 Chromium 浏览器的实用扩展。

> 安装前请核对扩展发布者、权限和隐私说明，并尽量使用官方商店或项目仓库。视频下载功能仅用于自己创作、已获授权或平台允许下载的内容；不要用于规避会员、付费或地区限制。

### AdGuard 广告拦截器

![AdGuard 广告拦截器界面](assets/extensions/adguard.png)

AdGuard 广告拦截器是一款跨浏览器的内容过滤扩展，可减少网页广告、跟踪器和恶意页面干扰。

- **功能：** 屏蔽横幅、弹窗和视频广告，阻止跟踪脚本，提供反钓鱼保护、元素拦截、过滤日志和自定义规则。
- **优点：** 默认规则开箱即用；可按网站临时停用；过滤规则和隐私选项丰富；支持 Chrome、Edge、Firefox 等浏览器。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/adguard-adblocker/bgnkhhnnamicmpeenaelnjfhikgbkllg) · [官方网站](https://adguard.com/zh_cn/adguard-browser-extension/overview.html)
- **GitHub：** [AdguardTeam/AdguardBrowserExtension](https://github.com/AdguardTeam/AdguardBrowserExtension)

### 篡改猴（Tampermonkey）

![篡改猴界面](assets/extensions/tampermonkey.png)

篡改猴是一款用户脚本管理器，让浏览器可以安装并运行针对特定网页的自定义脚本。

- **功能：** 安装、编辑、启停和更新用户脚本，按网址匹配运行规则，管理脚本权限、存储、备份与同步。
- **优点：** 用户脚本生态庞大；脚本管理集中；编辑器和更新机制完善；可用于给常用网站补充个性化功能。
- **安装：** [官方网站与浏览器安装入口](https://www.tampermonkey.net/)

### 青柠起始页

![青柠起始页界面](assets/extensions/lime-start.png)

青柠起始页是一款简洁的中文浏览器新标签页扩展，把搜索、快捷入口和背景美化放在同一页面。

- **功能：** 多搜索引擎、网站快捷方式与文件夹、便签、静态或动态壁纸、必应每日壁纸和深色模式。
- **优点：** 页面清爽、没有多余资讯流；自定义选项丰富；常用网站入口直观；适合替换浏览器默认新标签页。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/aajmeahnoefldipnjgodkobfdcpmapno) · [官方网站](https://limestart.cn/)

### 浮图秀（PhotoShow）

![浮图秀界面](assets/extensions/photoshow.png)

浮图秀可以在鼠标悬停于网页缩略图时弹出高清预览，适合快速查看图片而不必逐个打开详情页。

- **功能：** 悬停查看大图，保存、复制或在新标签页打开图片，并支持旋转、翻转等快捷操作及大量常见网站。
- **优点：** 减少反复点开和返回；预览速度快；快捷键操作顺手；支持的网站范围广。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/浮图秀/mgpdnhlllbpncjpgokgfogidhoegebod)
- **GitHub：** [Mr-VincentW/PhotoShow](https://github.com/Mr-VincentW/PhotoShow)（历史源码仓库；Manifest V3 迁移后的商店版本仍在维护，但仓库不再同步更新）

### 扩展管理器（Extension Manager）

![扩展管理器界面](assets/extensions/extension-manager.png)

Extension Manager 用一个弹出面板集中管理已经安装的浏览器扩展，适合扩展数量较多的用户。

- **功能：** 搜索、启用和停用扩展，创建分组和批量操作，按网址、浏览器配置、系统或时间编写自动开关规则，并支持扩展清单导入导出。
- **优点：** 不必反复进入浏览器扩展页面；自动规则适合工作、娱乐等不同场景；迁移扩展方便；开源且不收集用户隐私数据。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/extension-manager/efajbgpnlnobnkgdcgcnclngeolnmggp) · [官方文档](https://ext.jgrass.cc/)
- **GitHub：** [JasonGrass/auto-extension-manager](https://github.com/JasonGrass/auto-extension-manager)

### NeatDownloadManager Extension

![NeatDownloadManager Extension 界面](assets/extensions/neat-download-manager-extension.png)

NeatDownloadManager Extension 是 Neat Download Manager 桌面程序的浏览器连接组件，用来把网页下载交给桌面下载器处理。

- **功能：** 捕获浏览器下载链接，将任务发送到 Neat Download Manager，并协助识别网页中的音视频资源。
- **优点：** 与桌面端的多线程、断点续传和队列功能衔接自然；浏览器操作简单；适合已经使用 Neat Download Manager 的用户。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/neatdownloadmanager-exten/cpcifbdmkopohnnofedkjghjiclmhdah) · [桌面程序官网](https://neatdownloadmanager.com/)

> 使用前需要先安装并运行 Neat Download Manager 桌面程序，扩展本身不是独立下载器。

### IDM Integration Module

![IDM Integration Module 界面](assets/extensions/idm-integration-module.png)

IDM Integration Module 是 Internet Download Manager 的官方浏览器集成扩展，负责把浏览器下载交给 IDM。

- **功能：** 自动接管文件下载、调用 IDM 下载队列，并在受支持的网页媒体上显示下载面板。
- **优点：** 与 IDM 桌面端集成稳定；能利用 IDM 的分段下载、断点续传和计划任务；日常使用几乎不需要额外操作。
- **安装：** [Chrome 应用商店](https://chromewebstore.google.com/detail/idm-integration-module/ngpampappnmepgilojfohadhhmbhlaek) · [官方安装说明](https://www.internetdownloadmanager.com/register/new_faq/chrome_extension.html)

> 使用前需要先安装 Internet Download Manager 桌面程序；请只从 IDM 官方说明链接进入商店，避免安装仿冒扩展。

## 安卓软件

这里整理了 8 款安卓软件。部分软件同时提供 Windows、macOS、iOS 或 Linux 版本，每个条目都单独标明平台。

> 文件修改、无障碍、ADB、Shizuku、Root 和系统调优功能可能影响数据或设备稳定性，操作前请备份重要资料并确认自己理解相关权限。

### LocalSend

![LocalSend 安卓界面](assets/android/localsend.png)

LocalSend 是一款免费、开源的局域网文件传输工具，可以在不同系统的设备之间直接发送文件、文件夹和文本，无需云盘账号。

- **平台：** Android、iOS/iPadOS、Windows、macOS、Linux。
- **功能：** 自动发现同一局域网中的设备，发送文件、文件夹和文本，通过 HTTPS 加密传输，并可设置接收确认与 PIN 验证。
- **优点：** 跨平台覆盖完整；无需登录、互联网或第三方服务器；传输过程不压缩文件；界面简单。
- **官网/下载：** [localsend.org](https://localsend.org/)
- **GitHub：** [localsend/localsend](https://github.com/localsend/localsend)

### MT 管理器

![MT 管理器界面](assets/android/mt-manager.png)

MT 管理器是一款面向 Android 高级用户的双窗口文件管理与 APK 分析工具，兼顾日常文件操作和开发、逆向学习场景。

- **平台：** Android。
- **功能：** 双窗口文件管理、压缩与解压、文本与十六进制编辑、APK 查看和签名、Dex/Arsc/XML 分析、终端、网络存储及插件扩展。
- **优点：** 功能集中；双窗口复制移动效率高；对压缩包和 APK 的操作深入；用户手册完整且持续更新。
- **官网/下载：** [mt.cc](https://mt.cc/)

> 修改 APK、应用资源或他人程序时，请确保文件属于你本人或已获得明确授权，并遵守软件许可和当地法律。

### Via 浏览器

![Via 浏览器界面](assets/android/via.png)

Via 是一款强调轻量、速度和自定义的移动浏览器，适合不喜欢资讯流和臃肿功能的用户。

- **平台：** Android、iOS。
- **功能：** 多搜索引擎、广告过滤、夜间模式、书签与设置同步、网页保存、翻译、桌面模式、用户脚本和首页自定义。
- **优点：** 安装体积小；启动和浏览速度快；界面克制；首页、工具栏和网站设置具有较高自定义度。
- **官网/下载：** [viayoo.com](https://www.viayoo.com/) · [Google Play](https://play.google.com/store/apps/details?id=mark.via.gp)

### LX Music（洛雪音乐）

![LX Music 界面](assets/android/lx-music.png)

LX Music 是免费、开源的跨平台音乐播放器与音乐查找工具，适合管理歌单、本地音乐和自定义音源。

- **平台：** Android、Windows、macOS、Linux。
- **功能：** 音乐搜索与播放、歌单和收藏管理、歌词、桌面歌词、自定义音源，以及通过自建同步服务同步桌面端和移动端数据。
- **优点：** 免费、开源、无广告；桌面端与 Android 体验统一；界面清爽；自定义和同步能力丰富。
- **官网/下载：** [官方文档与下载说明](https://lxmusic.toside.cn/)
- **GitHub：** [桌面版](https://github.com/lyswhut/lx-music-desktop) · [移动版](https://github.com/lyswhut/lx-music-mobile)

> 项目本身不等于音乐版权授权。请只接入合法音源，并在内容授权允许的范围内播放或下载。

### Shizuku

![Shizuku 界面](assets/android/shizuku.png)

Shizuku 是一个开源的 Android 权限桥接工具，让支持它的应用通过 ADB 或 Root 启动的服务调用部分系统 API。

- **平台：** Android。
- **功能：** 通过无线调试、连接电脑执行 ADB，或 Root 启动服务；统一管理已授权应用；向兼容应用提供较高权限的系统接口。
- **优点：** 许多高级工具无需各自反复连接电脑；相比直接给所有应用 Root 权限更便于集中授权；开源且文档完善。
- **官网/下载：** [shizuku.rikka.app](https://shizuku.rikka.app/)
- **GitHub：** [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku)

> Shizuku 不会自动赋予所有 Root 能力，ADB 权限也会随系统版本和设备而不同。只授权可信应用，并在执行系统级操作前确认后果。

### GKD

![GKD 图标](assets/android/gkd.png)

GKD 是一款开源的 Android 自定义屏幕点击工具，通过无障碍服务、选择器和订阅规则自动处理指定界面上的重复操作。

- **平台：** Android。
- **功能：** 按应用和界面匹配节点，自动点击符合条件的控件，导入本地或远程规则订阅，并利用快照审查工具调试选择器。
- **优点：** 规则可审查、可分享、可按需启停；选择器比固定坐标更精确；适合跳过重复确认和简化固定流程。
- **官网/下载：** [gkd.li](https://gkd.li/)
- **GitHub：** [gkd-kit/gkd](https://github.com/gkd-kit/gkd)

> GKD 默认不提供具体规则。无障碍权限能够读取界面并执行点击，请只使用可信订阅，安装前查看规则内容和适用范围。

### 清浊

![清浊界面](assets/android/qingzhuo.png)

清浊是一款面向 Android 存储空间整理的清理工具，通过规则扫描常见缓存、日志和卸载残留。

- **平台：** Android。
- **功能：** 一键清理、应用通用清理、卸载残留与 APK 安装包清理、重复文件扫描、存储分类分析和相册整理。
- **优点：** 扫描项目清楚；清理功能集中但不繁琐；能辅助定位普通文件管理器里不容易发现的空间占用。
- **官网/下载：** [小米应用商店官方页面](https://app.mi.com/details?id=com.farplace.qingzhuo)

> 清理前应检查待删除清单，并为照片、聊天附件和工作文件保留备份；不要把“扫描到”直接等同于“可以安全删除”。

### Scene

![Scene 界面](assets/android/scene.png)

Scene 是面向 Android 高级用户的系统监控与性能调节工具，可根据设备权限提供不同深度的功能。

- **平台：** Android。
- **功能：** 查看 CPU、温度、功耗和帧率，配置应用场景与性能策略，并提供应用管理、屏幕参数、电池和系统辅助工具。
- **优点：** 监控数据集中；可针对不同应用切换策略；适合分析发热、耗电和掉帧问题；高级选项覆盖较广。
- **官网/下载：** [Scene 官方页面](http://vtools.omarea.com/)
- **GitHub：** [helloklf/vtools](https://github.com/helloklf/vtools)（公开代码主要对应较早版本，当前版本请以官方发布说明为准）

> ADB、Shizuku 和 Root 模式能开放不同功能。修改频率、温控、充电或系统参数存在不稳定、过热、耗电和数据风险；不了解某个选项时请保持默认值。

## 网站

这里整理了 4 个用途较广的网站，涵盖游戏模组、开发协作与数字文献检索。

> 使用网站前请核对域名、账号安全、服务条款和当地法律。下载模组、代码、电子书或论文时，请确认来源可信并拥有相应的访问和使用权。

### Nexus Mods

![Nexus Mods 网站标识](assets/websites/nexus-mods.png)

Nexus Mods 是覆盖大量单机游戏的模组分享与发现平台，适合寻找社区制作的玩法、画面、界面和便利性改造。

- **用途：** 浏览、筛选、下载和管理游戏模组，查看作者说明、依赖项、版本兼容性、用户反馈与合集。
- **功能：** 游戏专区、分类与搜索、模组页面、图片和视频预览、评论、Collections 合集，以及与 Vortex 管理器的联动。
- **优点：** 覆盖游戏多；社区和资料积累成熟；版本、依赖与更新信息相对集中；适合从发现模组一路走到安装管理。
- **网址：** [nexusmods.com](https://www.nexusmods.com/)

> 安装模组前请备份存档，核对游戏版本和依赖，并遵守作者许可及游戏发行商的联机规则。

### GameBanana

![GameBanana 网站预览](assets/websites/gamebanana.png)

GameBanana 是老牌游戏改造社区，集中展示由玩家制作的模组、皮肤、地图、声音、工具和教程。

- **用途：** 为支持社区改造的游戏寻找外观、关卡、音频和玩法内容，也可发布作品并参与讨论。
- **功能：** 按游戏与内容类型浏览、搜索和下载，评分与评论、作品展示、教程、请求和社区交流。
- **优点：** 社区创作氛围浓；许多小型或长青游戏拥有独立专区；预览素材和用户反馈便于安装前判断质量。
- **网址：** [gamebanana.com](https://gamebanana.com/)

> 社区上传内容并不等于官方背书；下载前应核对作者、更新时间、文件说明与授权范围。

### GitHub

![GitHub 标识](assets/websites/github.png)

GitHub 是以 Git 仓库为核心的代码托管与协作平台，也常被开源项目用于发布软件、文档和版本安装包。

- **用途：** 托管和查找代码，跟踪版本历史，与他人协作开发，并从项目的 Releases 页面获取正式发布版本。
- **功能：** 仓库、分支与提交记录、Issue、Pull Request、代码审查、Releases、Discussions、Actions 和 Pages。
- **优点：** 代码与修改历史透明；开源项目集中；协作、自动化和发布工具完整；便于追踪问题、更新与维护状态。
- **网址：** [github.com](https://github.com/)

> GitHub 只是托管平台，仓库或附件不一定安全、官方或持续维护；请核对所有者、Release 来源、签名或校验值。

### Z-Library（谨慎使用）

![Z-Library 历史页面预览](assets/websites/z-library.png)

Z-Library 通常被描述为电子书与学术文章的检索和下载服务，目录覆盖面广，但其域名、版权状态与合法性长期存在重大争议。

- **用途：** 按书名、作者、ISBN 或关键词查找书籍和文章的元数据；仅应获取公版、开放许可或自己已获授权的内容。
- **功能：** 目录检索、书目详情、格式筛选与个人书单等；实际入口和可用功能会频繁变化。
- **优点：** 目录规模和检索维度较丰富，但这并不代表其中每份文件都已获得权利人授权，因此本条目不是无条件使用推荐。
- **网址：** [项目背景与法律风险说明](https://en.wikipedia.org/wiki/Z-Library)（出于域名频繁变化、仿冒和法律风险，本清单不提供固定访问域名。）

> 版权与安全提醒：不同地区的法律不同，部分资源可能未经授权。请优先使用 Project Gutenberg、DOAB、DOAJ、Unpaywall、学校或公共图书馆等合法来源；不要在来源不明的仿冒站输入账号、密码或付款信息。

## 关于本清单

- 推荐内容基于个人使用场景，功能、平台、价格和许可可能随版本变化。
- 开源项目优先给出官方 GitHub 仓库；闭源项目给出官方网站或官方商店。
- 欢迎通过 Issue 或 Pull Request 补充体验、修正链接或推荐其他适用面较广的项目。
