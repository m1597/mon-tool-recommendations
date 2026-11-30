$ErrorActionPreference = 'Stop'

$repoRoot = Join-Path $PSScriptRoot '..'
$attributes = Get-Content -LiteralPath (Join-Path $repoRoot '.gitattributes') -Raw -Encoding UTF8
foreach ($rule in @('*.pdf binary', '*.png binary', '*.jpg binary')) {
    if (-not $attributes.Contains($rule)) { throw ".gitattributes 缺少二进制文件规则：$rule" }
}

$contentDocuments = @(Get-ChildItem -LiteralPath $repoRoot -File -Filter '*.md' | Where-Object Name -ne 'AGENTS.md' | Sort-Object Name)
$expectedDocuments = @('README.en.md', 'README.md')
if (($contentDocuments.Name -join ',') -ne ($expectedDocuments -join ',')) {
    throw "推荐内容应只保留中英文 README，实际为：$($contentDocuments.Name -join ', ')"
}

$zhGroups = @(
    @{
        Category = '电脑软件'
        Subgroups = @(
            @{ Heading = '影音播放'; Items = @('VLC','PotPlayer（64 位）','foobar2000','Honeyview','Spotify','Kazumi','AniCh'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '录屏与直播'; Items = @('OBS Studio','Bandicam','Lossless Scaling'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '创作与设计'; Items = @('Blender','DaVinci Resolve','draw.io（diagrams.net）'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '文档与效率'; Items = @('Typora','Obsidian','STranslate','Easy PDF','Snipaste','Wispr Flow'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '系统工具'; Items = @('Everything','QuickLook','WizTree','PowerToys','图吧工具箱','Escrcpy','火绒安全软件','Geek Uninstaller','HiBit Uninstaller'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '桌面美化'; Items = @('Wallpaper Engine','TranslucentTB','DeskBox'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '网络与下载'; Items = @('Internet Download Manager','Neat Download Manager','qBittorrent','Clash Verge Rev','Watt Toolkit','SakuraFrp 启动器'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'AI 与开发'; Items = @('ChatGPT（Codex）','DeepSeek Harness','ZCode','CC Switch','Serpent','ComfyUI','n8n','VMware Workstation'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = '协作与通讯'; Items = @('Slack','Telegram','Discord'); Labels = @('功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/software/' }
        )
    },
    @{
        Category = '浏览器插件'
        Subgroups = @(
            @{ Heading = '广告拦截与下载'; Items = @('AdGuard 广告拦截器','NeatDownloadManager Extension','IDM Integration Module'); Labels = @('功能','优点','安装'); Official = '(?m)^- \*\*安装[：:]\*\*'; Prefix = 'assets/extensions/' },
            @{ Heading = '页面与效率'; Items = @('篡改猴（Tampermonkey）','青柠起始页','浮图秀（PhotoShow）','扩展管理器（Extension Manager）'); Labels = @('功能','优点','安装'); Official = '(?m)^- \*\*安装[：:]\*\*'; Prefix = 'assets/extensions/' }
        )
    },
    @{
        Category = '安卓软件'
        Subgroups = @(
            @{ Heading = '系统与权限'; Items = @('MT 管理器','Shizuku','GKD','清浊','Scene'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/android/' },
            @{ Heading = '浏览、音乐与传输'; Items = @('Via 浏览器','LX Music（洛雪音乐）','LocalSend'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*'; Prefix = 'assets/android/' }
        )
    },
    @{
        Category = '网站'
        Subgroups = @(
            @{ Heading = 'AI 服务与技能'; Items = @('OpenRouter','Civitai（C 站）','skills.sh'); Labels = @('用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*'; Prefix = 'assets/websites/' },
            @{ Heading = '开发与游戏资源'; Items = @('GitHub','Nexus Mods','GameBanana'); Labels = @('用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*'; Prefix = 'assets/websites/' },
            @{ Heading = '社交与电子书'; Items = @('X（推特）','Z-Library（谨慎使用）'); Labels = @('用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*'; Prefix = 'assets/websites/' }
        )
    }
)

$enGroups = @(
    @{
        Category = 'Desktop Software'
        Subgroups = @(
            @{ Heading = 'Media Playback'; Items = @('VLC','PotPlayer (64-bit)','foobar2000','Honeyview','Spotify','Kazumi','AniCh'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Screen Recording and Streaming'; Items = @('OBS Studio','Bandicam','Lossless Scaling'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Creation and Design'; Items = @('Blender','DaVinci Resolve','draw.io (diagrams.net)'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Documents and Productivity'; Items = @('Typora','Obsidian','STranslate','Easy PDF','Snipaste','Wispr Flow'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'System Utilities'; Items = @('Everything','QuickLook','WizTree','PowerToys','Tuba Toolbox','Escrcpy','Huorong Internet Security','Geek Uninstaller','HiBit Uninstaller'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Desktop Customization'; Items = @('Wallpaper Engine','TranslucentTB','DeskBox'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Network and Downloads'; Items = @('Internet Download Manager','Neat Download Manager','qBittorrent','Clash Verge Rev','Watt Toolkit','SakuraFrp Launcher'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'AI and Development'; Items = @('ChatGPT (Codex)','DeepSeek Harness','ZCode','CC Switch','Serpent','ComfyUI','n8n','VMware Workstation'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' },
            @{ Heading = 'Collaboration and Communication'; Items = @('Slack','Telegram','Discord'); Labels = @('Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/software/' }
        )
    },
    @{
        Category = 'Browser Extensions'
        Subgroups = @(
            @{ Heading = 'Ad Blocking and Downloads'; Items = @('AdGuard AdBlocker','NeatDownloadManager Extension','IDM Integration Module'); Labels = @('Features','Advantages','Install'); Official = '(?m)^- \*\*Install[：:]\*\*'; Prefix = 'assets/extensions/' },
            @{ Heading = 'Page and Productivity'; Items = @('Tampermonkey','Lime Start Page','PhotoShow','Extension Manager'); Labels = @('Features','Advantages','Install'); Official = '(?m)^- \*\*Install[：:]\*\*'; Prefix = 'assets/extensions/' }
        )
    },
    @{
        Category = 'Android Apps'
        Subgroups = @(
            @{ Heading = 'System and Permissions'; Items = @('MT Manager','Shizuku','GKD','Qingzhuo','Scene'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/android/' },
            @{ Heading = 'Browsing, Music and Transfer'; Items = @('Via Browser','LX Music','LocalSend'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*'; Prefix = 'assets/android/' }
        )
    },
    @{
        Category = 'Websites'
        Subgroups = @(
            @{ Heading = 'AI Services and Skills'; Items = @('OpenRouter','Civitai','skills.sh'); Labels = @('Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*'; Prefix = 'assets/websites/' },
            @{ Heading = 'Development and Game Resources'; Items = @('GitHub','Nexus Mods','GameBanana'); Labels = @('Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*'; Prefix = 'assets/websites/' },
            @{ Heading = 'Social and E-books'; Items = @('X (Twitter)','Z-Library (Use with Caution)'); Labels = @('Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*'; Prefix = 'assets/websites/' }
        )
    }
)

function Test-Document {
    param($Path, $Name, $LanguageLink, $Scope, $Groups, $Total, $CountText)

    $content = Get-Content -LiteralPath $Path -Raw -Encoding UTF8
    if (-not $content.Contains($LanguageLink)) { throw "$Name 缺少语言切换链接。" }
    if (-not $content.Contains($CountText)) { throw "$Name 缺少总数说明：$CountText" }
    foreach ($scopeText in $Scope) { if (-not $content.Contains($scopeText)) { throw "$Name 缺少选录说明：$scopeText" } }
    foreach ($old in @('BROWSER-EXTENSIONS.md','ANDROID-APPS.md','WEBSITES.md','MON-Android-App-Recommendations.pdf','MON-Browser-Extension-Recommendations.pdf','MON-Website-Recommendations.pdf')) {
        if ($content.Contains($old)) { throw "$Name 仍引用旧分组文件：$old" }
    }
    $pdfLinks = [regex]::Matches($content, '(?i)\[[^\]]*PDF[^\]]*\]\((output/pdf/[^)]+\.pdf)\)')
    if ($pdfLinks.Count -ne 1 -or $pdfLinks[0].Groups[1].Value -ne 'output/pdf/MON-Tool-Recommendations.pdf') { throw "$Name 应且仅应链接一个中文总 PDF。" }

    $total = 0
    foreach ($group in $Groups) {
        $category = [regex]::Escape($group.Category)
        $categoryMatch = [regex]::Match($content, "(?ms)^## $category\r?\n(?<body>.*?)(?=^## |\z)")
        if (-not $categoryMatch.Success) { throw "$Name 缺少章节：$($group.Category)" }
        $categoryBody = $categoryMatch.Groups['body'].Value
        $subgroups = @([regex]::Matches($categoryBody, '(?m)^### (.+)$'))
        if ($subgroups.Count -ne $group.Subgroups.Count) { throw "$Name 的 $($group.Category) 应有 $($group.Subgroups.Count) 个分组，实际为 $($subgroups.Count) 个。" }

        foreach ($subgroup in $group.Subgroups) {
            $heading = [regex]::Escape($subgroup.Heading)
            $subgroupMatch = [regex]::Match($categoryBody, "(?ms)^### $heading\r?\n(?<body>.*?)(?=^### |\z)")
            if (-not $subgroupMatch.Success) { throw "$Name 缺少分组：$($subgroup.Heading)" }
            $subgroupBody = $subgroupMatch.Groups['body'].Value
            $items = @([regex]::Matches($subgroupBody, '(?m)^#### (.+)$') | ForEach-Object { $_.Groups[1].Value.Trim() })
            if (($items -join '|') -ne ($subgroup.Items -join '|')) { throw "$Name 的 $($subgroup.Heading) 条目或排序与项目清单不一致。" }

            $blocks = [regex]::Split($subgroupBody, '(?m)^#### ')
            for ($i = 1; $i -lt $blocks.Count; $i++) {
                $block = $blocks[$i]
                foreach ($label in $subgroup.Labels) {
                    if (-not ($block -match "(?m)^- \*\*$([regex]::Escape($label))[:：]\*\*")) {
                        throw "$Name 的 $($subgroup.Heading) 条目 $($items[$i-1]) 缺少字段：$label"
                    }
                }
                if (-not ($block -match $subgroup.Official)) {
                    throw "$Name 的 $($subgroup.Heading) 条目 $($items[$i-1]) 缺少官方入口字段。"
                }
                $image = [regex]::Match($block, '(?m)^!\[[^\]]+\]\(([^)]+)\)')
                if (-not $image.Success) { throw "$Name 的 $($subgroup.Heading) 条目 $($items[$i-1]) 缺少配图。" }
                $imagePath = $image.Groups[1].Value
                if (-not $imagePath.StartsWith($subgroup.Prefix)) { throw "$Name 的 $($items[$i-1]) 配图未放在 $($subgroup.Prefix)。" }
                if (-not (Test-Path -LiteralPath (Join-Path $repoRoot $imagePath))) { throw "$Name 引用图片不存在：$imagePath" }
            }
            $total += $items.Count
        }
    }
    if ($total -ne $Total) { throw "$Name 应合计 $Total 个条目，实际为 $total 个。" }
}

Test-Document -Path (Join-Path $repoRoot 'README.md') -Name 'README.md' -LanguageLink '[English](README.en.md)' -Scope @('应用较为广泛','专门化','官方试用版','未授权破解版本') -Groups $zhGroups -Total 71 -CountText '71 个项目'
Test-Document -Path (Join-Path $repoRoot 'README.en.md') -Name 'README.en.md' -LanguageLink '[简体中文](README.md)' -Scope @('broadly useful','specialized','authorized trial','unauthorized cracked copy') -Groups $enGroups -Total 71 -CountText '71 projects'

Write-Host 'README 检查通过：中英文各 16 个分组、71 个条目、71 张图片、字段与官方入口完整。'
