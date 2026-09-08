# MON 安卓软件推荐

[简体中文](ANDROID-APPS.md) | [English](ANDROID-APPS.en.md)

[下载图文 PDF](output/pdf/MON-Android-App-Recommendations.pdf)

> 配图来自对应软件的官方网站、官方应用商店或官方 GitHub 仓库，仅用于展示界面与产品特点。

这里整理了 8 款我常用或愿意推荐的安卓软件。部分软件同时提供 Windows、macOS、iOS 或 Linux 版本，每个条目都单独标明了平台。

> 选录原则：笔者只推荐应用较为广泛、适合多数用户的软件、浏览器插件、安卓应用和网站；高度专门化、仅服务少数场景的软件与网站不纳入本清单。

> 请优先从官方网站、官方应用商店或项目仓库下载。涉及文件修改、无障碍、ADB、Shizuku、Root 和系统调优的功能可能影响数据或设备稳定性，操作前请备份重要资料并确认自己理解相关权限。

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

## 关于本清单

- 软件的平台、功能、价格和授权方式可能随版本变化，请以官方页面为准。
- 本清单不提供修改版、破解包或来源不明的 APK。
- 欢迎通过 Issue 或 Pull Request 补充体验、修正链接或推荐其他安卓软件。