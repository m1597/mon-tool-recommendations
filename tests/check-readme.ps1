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
        Category = '软件'
        Subgroups = @(
            @{ Heading = '影音播放'; Items = @('VLC','PotPlayer（64 位）','foobar2000','Honeyview','Spotify','Kazumi','AniCh','LX Music（洛雪音乐）','VideoCaptioner'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '录屏与直播'; Items = @('OBS Studio','Bandicam','Lossless Scaling'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '创作与设计'; Items = @('Blender','DaVinci Resolve','Tripo AI','draw.io（diagrams.net）'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '文档与效率'; Items = @('Typora','Obsidian','STranslate','Easy PDF','Snipaste','Wispr Flow'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '系统维护与清理'; Items = @('Everything','QuickLook','WizTree','PowerToys','图吧工具箱','清浊','火绒安全软件','Geek Uninstaller','HiBit Uninstaller','EarTrumpet'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '设备与权限'; Items = @('Escrcpy','雹（Hail）','MT 管理器','Shizuku','GKD','Scene','F-Droid'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '桌面美化'; Items = @('Wallpaper Engine','TranslucentTB','DeskBox','ExplorerPatcher'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '网络与下载'; Items = @('Internet Download Manager','Neat Download Manager','qBittorrent','Clash Verge Rev','Watt Toolkit','SakuraFrp 启动器','Xshell 与 Xftp'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '浏览与传输'; Items = @('Via 浏览器','LocalSend'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = 'AI 与开发'; Items = @('ChatGPT（Codex）','DeepSeek Harness','ZCode','CC Switch','Serpent','ComfyUI','n8n','VMware Workstation','Agents Anywhere'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' },
            @{ Heading = '协作与通讯'; Items = @('Slack','Telegram','Discord'); Labels = @('平台','功能','优点'); Official = '(?m)^- \*\*(官网|官网/下载)[：:]\*\*' }
        )
    },
    @{
        Category = '浏览器插件'
        Subgroups = @(
            @{ Heading = '广告拦截与下载'; Items = @('AdGuard 广告拦截器','NeatDownloadManager Extension','IDM Integration Module'); Labels = @('平台','功能','优点','安装'); Official = '(?m)^- \*\*安装[：:]\*\*' },
            @{ Heading = '页面与效率'; Items = @('篡改猴（Tampermonkey）','青柠起始页','浮图秀（PhotoShow）','扩展管理器（Extension Manager）'); Labels = @('平台','功能','优点','安装'); Official = '(?m)^- \*\*安装[：:]\*\*' }
        )
    },
    @{
        Category = '网站'
        Subgroups = @(
            @{ Heading = 'AI 服务与技能'; Items = @('OpenRouter','Civitai（C 站）','skills.sh','SiliconFlow（硅基流动）'); Labels = @('平台','用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*' },
            @{ Heading = '开发与游戏资源'; Items = @('GitHub','Nexus Mods','GameBanana','立创开源硬件平台'); Labels = @('平台','用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*' },
            @{ Heading = '智能家居'; Items = @('Home Assistant','Homebridge'); Labels = @('平台','用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*' },
            @{ Heading = '社交与内容'; Items = @('X（推特）','Pixiv','Z-Library（谨慎使用）'); Labels = @('平台','用途','功能','优点'); Official = '(?m)^- \*\*网址[：:]\*\*' }
        )
    }
)

$enGroups = @(
    @{
        Category = 'Software'
        Subgroups = @(
            @{ Heading = 'Media Playback'; Items = @('VLC','PotPlayer (64-bit)','foobar2000','Honeyview','Spotify','Kazumi','AniCh','LX Music','VideoCaptioner'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Screen Recording and Streaming'; Items = @('OBS Studio','Bandicam','Lossless Scaling'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Creation and Design'; Items = @('Blender','DaVinci Resolve','Tripo AI','draw.io (diagrams.net)'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Documents and Productivity'; Items = @('Typora','Obsidian','STranslate','Easy PDF','Snipaste','Wispr Flow'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'System Maintenance and Cleanup'; Items = @('Everything','QuickLook','WizTree','PowerToys','Tuba Toolbox','Qingzhuo','Huorong Internet Security','Geek Uninstaller','HiBit Uninstaller','EarTrumpet'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Devices and Permissions'; Items = @('Escrcpy','Hail','MT Manager','Shizuku','GKD','Scene','F-Droid'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Desktop Customization'; Items = @('Wallpaper Engine','TranslucentTB','DeskBox','ExplorerPatcher'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Network and Downloads'; Items = @('Internet Download Manager','Neat Download Manager','qBittorrent','Clash Verge Rev','Watt Toolkit','SakuraFrp Launcher','Xshell and Xftp'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Browsing and Transfer'; Items = @('Via Browser','LocalSend'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'AI and Development'; Items = @('ChatGPT (Codex)','DeepSeek Harness','ZCode','CC Switch','Serpent','ComfyUI','n8n','VMware Workstation','Agents Anywhere'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' },
            @{ Heading = 'Collaboration and Communication'; Items = @('Slack','Telegram','Discord'); Labels = @('Platforms','Features','Advantages'); Official = '(?m)^- \*\*(Website|Website/Download)[：:]\*\*' }
        )
    },
    @{
        Category = 'Browser Extensions'
        Subgroups = @(
            @{ Heading = 'Ad Blocking and Downloads'; Items = @('AdGuard AdBlocker','NeatDownloadManager Extension','IDM Integration Module'); Labels = @('Platforms','Features','Advantages','Install'); Official = '(?m)^- \*\*Install[：:]\*\*' },
            @{ Heading = 'Page and Productivity'; Items = @('Tampermonkey','Lime Start Page','PhotoShow','Extension Manager'); Labels = @('Platforms','Features','Advantages','Install'); Official = '(?m)^- \*\*Install[：:]\*\*' }
        )
    },
    @{
        Category = 'Websites'
        Subgroups = @(
            @{ Heading = 'AI Services and Skills'; Items = @('OpenRouter','Civitai','skills.sh','SiliconFlow'); Labels = @('Platforms','Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*' },
            @{ Heading = 'Development and Game Resources'; Items = @('GitHub','Nexus Mods','GameBanana','OSHWHub'); Labels = @('Platforms','Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*' },
            @{ Heading = 'Smart Home'; Items = @('Home Assistant','Homebridge'); Labels = @('Platforms','Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*' },
            @{ Heading = 'Social and Content'; Items = @('X (Twitter)','Pixiv','Z-Library (Use with Caution)'); Labels = @('Platforms','Use','Features','Advantages'); Official = '(?m)^- \*\*Website[：:]\*\*' }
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
                if (-not $imagePath.StartsWith('assets/')) { throw "$Name 的 $($items[$i-1]) 配图未放在 assets/。" }
                if (-not (Test-Path -LiteralPath (Join-Path $repoRoot $imagePath))) { throw "$Name 引用图片不存在：$imagePath" }
            }
            $total += $items.Count
        }
    }
    if ($total -ne $Total) { throw "$Name 应合计 $Total 个条目，实际为 $total 个。" }
}

Test-Document -Path (Join-Path $repoRoot 'README.md') -Name 'README.md' -LanguageLink '[English](README.en.md)' -Scope @('应用较为广泛','专门化','官方试用版','未授权破解版本') -Groups $zhGroups -Total 84 -CountText '84 个项目'
Test-Document -Path (Join-Path $repoRoot 'README.en.md') -Name 'README.en.md' -LanguageLink '[简体中文](README.md)' -Scope @('broadly useful','specialized','authorized trial','unauthorized cracked copy') -Groups $enGroups -Total 84 -CountText '84 projects'

Write-Host 'README 检查通过：中英文各 3 大部分、17 个分组、84 个条目、平台/图片/官方入口完整。'
