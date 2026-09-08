$ErrorActionPreference = 'Stop'

$documents = @(
    @{
        Path = Join-Path $PSScriptRoot '..\ANDROID-APPS.md'
        Apps = @('LocalSend', 'MT 管理器', 'Via 浏览器', 'LX Music（洛雪音乐）', 'Shizuku', 'GKD', '清浊', 'Scene')
        Labels = @('平台', '功能', '优点', '官网/下载')
        LanguageLink = '[English](ANDROID-APPS.en.md)'
        CrossPlatform = @('Android、iOS/iPadOS、Windows、macOS、Linux', 'Android、iOS', 'Android、Windows、macOS、Linux')
    },
    @{
        Path = Join-Path $PSScriptRoot '..\ANDROID-APPS.en.md'
        Apps = @('LocalSend', 'MT Manager', 'Via Browser', 'LX Music', 'Shizuku', 'GKD', 'Qingzhuo', 'Scene')
        Labels = @('Platforms', 'Features', 'Advantages', 'Website/Download')
        LanguageLink = '[简体中文](ANDROID-APPS.md)'
        CrossPlatform = @('Android, iOS/iPadOS, Windows, macOS, and Linux', 'Android and iOS', 'Android, Windows, macOS, and Linux')
    }
)

foreach($document in $documents){
    $content=Get-Content -LiteralPath $document.Path -Raw -Encoding UTF8
    $name=Split-Path $document.Path -Leaf
    $headings=([regex]::Matches($content,'(?m)^### .+$')).Count
    if($headings -ne $document.Apps.Count){throw "$name 应包含 $($document.Apps.Count) 个应用，实际为 $headings 个。"}
    foreach($app in $document.Apps){if($content -notmatch [regex]::Escape($app)){throw "$name 缺少应用：$app"}}
    foreach($label in $document.Labels){$count=([regex]::Matches($content,"(?m)^- \*\*$([regex]::Escape($label))[:：]\*\*")).Count;if($count -ne $document.Apps.Count){throw "$name 的字段 $label 应有 $($document.Apps.Count) 项，实际为 $count 项。"}}
    foreach($platform in $document.CrossPlatform){if(-not $content.Contains($platform)){throw "$name 缺少跨平台说明：$platform"}}
    if(-not $content.Contains($document.LanguageLink)){throw "$name 缺少语言切换链接。"}
    $images=[regex]::Matches($content,'(?m)^!\[[^\]]+\]\((assets/android/[^)]+\.png)\)$')
    if($images.Count -ne $document.Apps.Count){throw "$name 应包含 $($document.Apps.Count) 张图片，实际为 $($images.Count) 张。"}
    foreach($image in $images){$absolute=Join-Path (Split-Path $document.Path -Parent) $image.Groups[1].Value;if(-not(Test-Path -LiteralPath $absolute)){throw "$name 引用图片不存在：$($image.Groups[1].Value)"}}
    if($content -notmatch '(Root|root)' -or $content -notmatch '(ADB|Shizuku)' -or $content -notmatch '(备份|Back up)'){throw "$name 缺少高级权限风险提示。"}
    Write-Host "$name 检查通过：$headings 个应用、平台与风险说明完整、$($images.Count) 张图片。"
}