$ErrorActionPreference = 'Stop'

$attributesPath = Join-Path $PSScriptRoot '..\.gitattributes'
$attributes = Get-Content -LiteralPath $attributesPath -Raw -Encoding UTF8

$repoRoot = Join-Path $PSScriptRoot '..'
$markdownFiles = Get-ChildItem -LiteralPath $repoRoot -File -Filter '*.md'
$deprecatedPdfNames = @('MON-Android-App-Recommendations.pdf', 'MON-Browser-Extension-Recommendations.pdf', 'MON-Website-Recommendations.pdf')
foreach ($markdownFile in $markdownFiles) {
    $markdown = Get-Content -LiteralPath $markdownFile.FullName -Raw -Encoding UTF8
    foreach ($deprecatedName in $deprecatedPdfNames) {
        if ($markdown.Contains($deprecatedName)) { throw "$($markdownFile.Name) 仍引用旧分组 PDF：$deprecatedName" }
    }
}
foreach ($rule in @('*.pdf binary', '*.png binary', '*.jpg binary')) {
    if (-not $attributes.Contains($rule)) { throw ".gitattributes 缺少二进制文件规则：$rule" }
}

$documents = @(
    @{
        Path = Join-Path $PSScriptRoot '..\README.md'
        Tools = @(
            'OBS Studio', 'Bandicam', 'Geek Uninstaller', 'Clash Verge Rev',
            'DeskBox', 'Escrcpy', 'Everything', 'Neat Download Manager',
            'Internet Download Manager', 'foobar2000', 'Honeyview', 'PotPlayer',
            'PowerToys', 'qBittorrent', 'Typora', 'WizTree',
            '福昕 PDF 阅读器', 'Serpent', 'draw.io', 'Watt Toolkit',
            'CC Switch', 'ChatGPT（Codex）', '火绒安全软件', 'Spotify',
            'SakuraFrp 启动器', 'Kazumi', 'Lossless Scaling', 'DeepSeek Harness'
        )
        Labels = @('功能', '优点', '官网')
        LanguageLink = '[English](README.en.md)'
    },
    @{
        Path = Join-Path $PSScriptRoot '..\README.en.md'
        Tools = @(
            'OBS Studio', 'Bandicam', 'Geek Uninstaller', 'Clash Verge Rev',
            'DeskBox', 'Escrcpy', 'Everything', 'Neat Download Manager',
            'Internet Download Manager', 'foobar2000', 'Honeyview', 'PotPlayer',
            'PowerToys', 'qBittorrent', 'Typora', 'WizTree',
            'Foxit PDF Reader', 'Serpent', 'draw.io', 'Watt Toolkit',
            'CC Switch', 'ChatGPT (Codex)', 'Huorong Internet Security', 'Spotify',
            'SakuraFrp Launcher', 'Kazumi', 'Lossless Scaling', 'DeepSeek Harness'
        )
        Labels = @('Features', 'Advantages', 'Website')
        LanguageLink = '[简体中文](README.md)'
    }
)

foreach ($document in $documents) {
    $content = Get-Content -LiteralPath $document.Path -Raw -Encoding UTF8
    $name = Split-Path $document.Path -Leaf

    $missingTools = @($document.Tools | Where-Object { $content -notmatch [regex]::Escape($_) })
    if ($missingTools.Count -gt 0) {
        throw "$name 缺少工具：$($missingTools -join ', ')"
    }

    $groupHeadingCount = ([regex]::Matches($content, '(?m)^## (四个组别|电脑软件|Four Groups|Desktop Software)\r?$')).Count
    if ($groupHeadingCount -ne 2) {
        throw "$name 应包含四组导航和电脑软件章节，实际找到 $groupHeadingCount 个对应标题。"
    }

    $requiredGroups = if ($name -eq 'README.md') { @('电脑软件', '浏览器插件', '安卓软件', '网站', '应用较为广泛', '专门化') } else { @('Desktop software', 'Browser extensions', 'Android apps', 'Websites', 'broadly useful', 'specialized') }
    foreach ($group in $requiredGroups) {
        if (-not $content.Contains($group)) { throw "$name 缺少分组或选录范围说明：$group" }
    }

    if ($content -match '(?i)Arctime') {
        throw "$name 仍包含已删除的 Arctime 条目。"
    }

    $toolHeadingCount = ([regex]::Matches($content, '(?m)^### .+$')).Count
    if ($toolHeadingCount -ne $document.Tools.Count) {
        throw "$name 应包含 $($document.Tools.Count) 个工具条目，实际为 $toolHeadingCount 个。"
    }

    foreach ($label in $document.Labels) {
        $count = ([regex]::Matches($content, "(?m)^- \*\*$label[:：]\*\*")).Count
        if ($count -ne $document.Tools.Count) {
            throw "$name 的每个工具都应包含字段 $label，实际找到 $count 项。"
        }
    }

    if (-not $content.Contains($document.LanguageLink)) {
        throw "$name 缺少语言切换链接。"
    }

    $links = [regex]::Matches($content, '(?<!!)\[[^\]]+\]\(([^)]+)\)')
    foreach ($link in $links) {
        $target = $link.Groups[1].Value
        if ($target -notmatch '^(https://|#|README\.md$|README\.en\.md$|output/pdf/MON-Tool-Recommendations\.pdf$|BROWSER-EXTENSIONS(?:\.en)?\.md$|output/pdf/MON-Browser-Extension-Recommendations\.pdf$|ANDROID-APPS(?:\.en)?\.md$|output/pdf/MON-Android-App-Recommendations\.pdf$|WEBSITES(?:\.en)?\.md$|output/pdf/MON-Website-Recommendations\.pdf$)') {
            throw "$name 中发现无效链接：$target"
        }
    }

    $imageCount = ([regex]::Matches($content, '(?m)^!\[[^\]]+\]\(assets/software/[^)]+\.png\)$')).Count
    if ($imageCount -ne $document.Tools.Count) {
        throw "$name 应包含 $($document.Tools.Count) 张软件图片，实际为 $imageCount 张。"
    }

    $imagePaths = [regex]::Matches($content, '(?m)^!\[[^\]]+\]\((assets/software/[^)]+\.png)\)$')
    foreach ($image in $imagePaths) {
        $absoluteImage = Join-Path (Split-Path $document.Path -Parent) $image.Groups[1].Value
        if (-not (Test-Path -LiteralPath $absoluteImage)) {
            throw "$name 引用的图片不存在：$($image.Groups[1].Value)"
        }
    }

    Write-Host "$name 检查通过：$($document.Tools.Count) 个工具、四组导航完整、$imageCount 张图片、$($links.Count) 个有效链接。"
}
