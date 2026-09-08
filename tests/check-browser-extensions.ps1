$ErrorActionPreference = 'Stop'

$documents = @(
    @{
        Path = Join-Path $PSScriptRoot '..\BROWSER-EXTENSIONS.md'
        Tools = @('AdGuard 广告拦截器', '篡改猴（Tampermonkey）', '青柠起始页', '浮图秀（PhotoShow）', '扩展管理器（Extension Manager）', 'NeatDownloadManager Extension', 'IDM Integration Module', 'Bilibili Evolved', 'bilibili Pro', '下载视频小助手')
        Labels = @('功能', '优点', '安装')
        LanguageLink = '[English](BROWSER-EXTENSIONS.en.md)'
        SafetyTerms = @('已获授权', '平台协议', '著作权')
    },
    @{
        Path = Join-Path $PSScriptRoot '..\BROWSER-EXTENSIONS.en.md'
        Tools = @('AdGuard AdBlocker', 'Tampermonkey', 'Lime Start Page', 'PhotoShow', 'Extension Manager', 'NeatDownloadManager Extension', 'IDM Integration Module', 'Bilibili Evolved', 'bilibili Pro', 'Download Video Helper')
        Labels = @('Features', 'Advantages', 'Install')
        LanguageLink = '[简体中文](BROWSER-EXTENSIONS.md)'
        SafetyTerms = @('have permission', 'platform terms', 'copyright')
    }
)

foreach ($document in $documents) {
    $content = Get-Content -LiteralPath $document.Path -Raw -Encoding UTF8
    $name = Split-Path $document.Path -Leaf
    $headingCount = ([regex]::Matches($content, '(?m)^### .+$')).Count
    if ($headingCount -ne $document.Tools.Count) {
        throw "$name 应包含 $($document.Tools.Count) 个扩展条目，实际为 $headingCount 个。"
    }
    foreach ($tool in $document.Tools) {
        if ($content -notmatch [regex]::Escape($tool)) { throw "$name 缺少扩展：$tool" }
    }
    foreach ($label in $document.Labels) {
        $count = ([regex]::Matches($content, "(?m)^- \*\*$label[:：]\*\*")).Count
        if ($count -ne $document.Tools.Count) { throw "$name 的字段 $label 应有 $($document.Tools.Count) 项，实际为 $count 项。" }
    }
    if (-not $content.Contains($document.LanguageLink)) { throw "$name 缺少语言切换链接。" }
    if ($content.Contains('`r`n')) { throw "$name 包含错误的换行转义文本。" }
    foreach ($term in $document.SafetyTerms) {
        if (-not $content.Contains($term)) { throw "$name 缺少安全提示：$term" }
    }
    $imageMatches = [regex]::Matches($content, '(?m)^!\[[^\]]+\]\((assets/extensions/[^)]+\.png)\)$')
    if ($imageMatches.Count -ne $document.Tools.Count) { throw "$name 应包含 $($document.Tools.Count) 张扩展图片，实际为 $($imageMatches.Count) 张。" }
    foreach ($image in $imageMatches) {
        $absolute = Join-Path (Split-Path $document.Path -Parent) $image.Groups[1].Value
        if (-not (Test-Path -LiteralPath $absolute)) { throw "$name 引用的图片不存在：$($image.Groups[1].Value)" }
    }
    Write-Host "$name 检查通过：$headingCount 个扩展、$($imageMatches.Count) 张图片、安全提示完整。"
}