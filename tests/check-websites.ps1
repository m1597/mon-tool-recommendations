$ErrorActionPreference = 'Stop'

$documents = @(
    @{ Path = Join-Path $PSScriptRoot '..\WEBSITES.md'; Sites = @('Nexus Mods','GameBanana','GitHub','Z-Library（谨慎使用）'); Labels = @('用途','功能','优点','网址'); LanguageLink = '[English](WEBSITES.en.md)'; Scope = '应用较为广泛'; Specialized = '专门化'; Warning = @('版权','法律','仿冒') },
    @{ Path = Join-Path $PSScriptRoot '..\WEBSITES.en.md'; Sites = @('Nexus Mods','GameBanana','GitHub','Z-Library (Use with Caution)'); Labels = @('Use','Features','Advantages','Website'); LanguageLink = '[简体中文](WEBSITES.md)'; Scope = 'broadly useful'; Specialized = 'specialized'; Warning = @('Copyright','laws','phishing') }
)

foreach ($document in $documents) {
    $content = Get-Content -LiteralPath $document.Path -Raw -Encoding UTF8
    $name = Split-Path $document.Path -Leaf
    $headings = ([regex]::Matches($content, '(?m)^### .+$')).Count
    if ($headings -ne $document.Sites.Count) { throw "$name 应包含 $($document.Sites.Count) 个网站，实际为 $headings 个。" }
    foreach ($site in $document.Sites) { if ($content -notmatch [regex]::Escape($site)) { throw "$name 缺少网站：$site" } }
    foreach ($label in $document.Labels) { $count = ([regex]::Matches($content, "(?m)^- \*\*$([regex]::Escape($label))[:：]\*\*")).Count; if ($count -ne $document.Sites.Count) { throw "$name 的字段 $label 应有 $($document.Sites.Count) 项，实际为 $count 项。" } }
    if (-not $content.Contains($document.LanguageLink)) { throw "$name 缺少语言切换链接。" }
    if (-not $content.Contains($document.Scope) -or -not $content.Contains($document.Specialized)) { throw "$name 缺少适用面与专门化项目的选录说明。" }
    foreach ($warning in $document.Warning) { if ($content -notmatch [regex]::Escape($warning)) { throw "$name 的 Z-Library 条目缺少风险提示：$warning" } }
    if ($content -match '(?i)(z-lib\.|singlelogin\.)') { throw "$name 不应提供未经稳定核验的 Z-Library 访问域名。" }
    $images = [regex]::Matches($content, '(?m)^!\[[^\]]+\]\((assets/websites/[^)]+\.png)\)$')
    if ($images.Count -ne $document.Sites.Count) { throw "$name 应包含 $($document.Sites.Count) 张图片，实际为 $($images.Count) 张。" }
    foreach ($image in $images) { $absolute = Join-Path (Split-Path $document.Path -Parent) $image.Groups[1].Value; if (-not (Test-Path -LiteralPath $absolute)) { throw "$name 引用图片不存在：$($image.Groups[1].Value)" } }
    Write-Host "$name 检查通过：$headings 个网站、选录范围与风险说明完整、$($images.Count) 张图片。"
}