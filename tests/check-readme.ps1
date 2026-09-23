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

$documents = @(
    @{
        Path = Join-Path $repoRoot 'README.md'; LanguageLink = '[English](README.en.md)'; Scope = @('应用较为广泛','专门化','官方试用版','未授权破解版本')
        Groups = @(
            @{ Heading='电脑软件'; Items=@('OBS Studio','Bandicam','Snipaste','Typora','Easy PDF','STranslate','Serpent','draw.io（diagrams.net）','Watt Toolkit','CC Switch','ChatGPT（Codex）','ZCode','Geek Uninstaller','HiBit Uninstaller','DeskBox','TranslucentTB','Escrcpy','Everything','QuickLook','PowerToys','WizTree','火绒安全软件','DeepSeek Harness','Clash Verge Rev','Neat Download Manager','Internet Download Manager','qBittorrent','SakuraFrp 启动器','foobar2000','Honeyview','PotPlayer（64 位）','Spotify','Kazumi','Lossless Scaling'); Labels=@('功能','优点','官网'); ImagePrefix='assets/software/' },
            @{ Heading='浏览器插件'; Items=@('AdGuard 广告拦截器','篡改猴（Tampermonkey）','青柠起始页','浮图秀（PhotoShow）','扩展管理器（Extension Manager）','NeatDownloadManager Extension','IDM Integration Module'); Labels=@('功能','优点','安装'); ImagePrefix='assets/extensions/' },
            @{ Heading='安卓软件'; Items=@('LocalSend','MT 管理器','Via 浏览器','LX Music（洛雪音乐）','Shizuku','GKD','清浊','Scene'); Labels=@('平台','功能','优点','官网/下载'); ImagePrefix='assets/android/' },
            @{ Heading='网站'; Items=@('Nexus Mods','GameBanana','GitHub','Z-Library（谨慎使用）'); Labels=@('用途','功能','优点','网址'); ImagePrefix='assets/websites/' }
        )
    },
    @{
        Path = Join-Path $repoRoot 'README.en.md'; LanguageLink = '[简体中文](README.md)'; Scope = @('broadly useful','specialized','authorized trial','unauthorized cracked copy')
        Groups = @(
            @{ Heading='Desktop Software'; Items=@('OBS Studio','Bandicam','Snipaste','Typora','Easy PDF','STranslate','Serpent','draw.io (diagrams.net)','Watt Toolkit','CC Switch','ChatGPT (Codex)','ZCode','Geek Uninstaller','HiBit Uninstaller','DeskBox','TranslucentTB','Escrcpy','Everything','QuickLook','PowerToys','WizTree','Huorong Internet Security','DeepSeek Harness','Clash Verge Rev','Neat Download Manager','Internet Download Manager','qBittorrent','SakuraFrp Launcher','foobar2000','Honeyview','PotPlayer (64-bit)','Spotify','Kazumi','Lossless Scaling'); Labels=@('Features','Advantages','Website'); ImagePrefix='assets/software/' },
            @{ Heading='Browser Extensions'; Items=@('AdGuard AdBlocker','Tampermonkey','Lime Start Page','PhotoShow','Extension Manager','NeatDownloadManager Extension','IDM Integration Module'); Labels=@('Features','Advantages','Install'); ImagePrefix='assets/extensions/' },
            @{ Heading='Android Apps'; Items=@('LocalSend','MT Manager','Via Browser','LX Music','Shizuku','GKD','Qingzhuo','Scene'); Labels=@('Platforms','Features','Advantages','Website/Download'); ImagePrefix='assets/android/' },
            @{ Heading='Websites'; Items=@('Nexus Mods','GameBanana','GitHub','Z-Library (Use with Caution)'); Labels=@('Use','Features','Advantages','Website'); ImagePrefix='assets/websites/' }
        )
    }
)

$deprecated = @('BROWSER-EXTENSIONS.md','ANDROID-APPS.md','WEBSITES.md','MON-Android-App-Recommendations.pdf','MON-Browser-Extension-Recommendations.pdf','MON-Website-Recommendations.pdf')
foreach ($document in $documents) {
    $content = Get-Content -LiteralPath $document.Path -Raw -Encoding UTF8
    $name = Split-Path $document.Path -Leaf
    if (-not $content.Contains($document.LanguageLink)) { throw "$name 缺少语言切换链接。" }
    foreach ($scopeText in $document.Scope) { if (-not $content.Contains($scopeText)) { throw "$name 缺少选录说明：$scopeText" } }
    foreach ($old in $deprecated) { if ($content.Contains($old)) { throw "$name 仍引用旧分组文件：$old" } }
    $pdfLinks = [regex]::Matches($content, '(?i)\[[^\]]*PDF[^\]]*\]\((output/pdf/[^)]+\.pdf)\)')
    if ($pdfLinks.Count -ne 1 -or $pdfLinks[0].Groups[1].Value -ne 'output/pdf/MON-Tool-Recommendations.pdf') { throw "$name 应且仅应链接一个中文总 PDF。" }
    $total = 0
    foreach ($group in $document.Groups) {
        $heading = [regex]::Escape($group.Heading)
        $sectionMatch = [regex]::Match($content, "(?ms)^## $heading\r?\n(?<body>.*?)(?=^## |\z)")
        if (-not $sectionMatch.Success) { throw "$name 缺少章节：$($group.Heading)" }
        $section = $sectionMatch.Groups['body'].Value
        $headingCount = ([regex]::Matches($section, '(?m)^### .+$')).Count
        if ($headingCount -ne $group.Items.Count) { throw "$name 的 $($group.Heading) 应有 $($group.Items.Count) 个条目，实际为 $headingCount 个。" }
        $actualItems = @([regex]::Matches($section, '(?m)^### (.+)$') | ForEach-Object { $_.Groups[1].Value.Trim() })
        if (($actualItems -join '|') -ne ($group.Items -join '|')) { throw "$name 的 $($group.Heading) 条目或排序与项目清单不一致。" }
        foreach ($label in $group.Labels) {
            $labelCount = ([regex]::Matches($section, "(?m)^- \*\*$([regex]::Escape($label))[:：]\*\*")).Count
            if ($labelCount -ne $group.Items.Count) { throw "$name 的 $($group.Heading) 字段 $label 应有 $($group.Items.Count) 项，实际为 $labelCount 项。" }
        }
        $imagePattern = '(?m)^!\[[^\]]+\]\((' + [regex]::Escape($group.ImagePrefix) + '[^)]+\.(?:png|jpg))\)$'
        $images = [regex]::Matches($section, $imagePattern)
        if ($images.Count -ne $group.Items.Count) { throw "$name 的 $($group.Heading) 应有 $($group.Items.Count) 张图片，实际为 $($images.Count) 张。" }
        foreach ($image in $images) { $path = Join-Path $repoRoot $image.Groups[1].Value; if (-not (Test-Path -LiteralPath $path)) { throw "$name 引用图片不存在：$($image.Groups[1].Value)" } }
        $total += $headingCount
    }
    if ($total -ne 53) { throw "$name 应合计 53 个条目，实际为 $total 个。" }
    foreach ($removed in @('Foxit PDF Reader','福昕 PDF 阅读器','Bilibili Evolved','bilibili Pro','下载视频小助手','Download Video Helper')) {
        if ($content.Contains($removed)) { throw "$name 仍保留已删除项目：$removed" }
    }
    Write-Host "$name 检查通过：4 个章节、53 个条目、53 张图片、仅 1 个 PDF 链接。"
}
