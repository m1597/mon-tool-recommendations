$ErrorActionPreference = 'Stop'

$agentsPath = Join-Path $PSScriptRoot '..\AGENTS.md'
$content = Get-Content -LiteralPath $agentsPath -Raw -Encoding UTF8

$requiredRules = @(
    'Git commit',
    'README.md',
    'README.en.md',
    '电脑软件、浏览器插件、安卓软件、网站',
    '适用面较广',
    '同名',
    '官方 GitHub',
    'assets/',
    '版权、法律、权限、数据备份或安全风险提示',
    'MON-Tool-Recommendations.pdf',
    '一项一行：名称 + 用途',
    '不为每个条目强制换页',
    '所有页面渲染为图片',
    '明确要求“上传”或“推送”',
    '远端分支一致'
)

foreach ($rule in $requiredRules) {
    if (-not $content.Contains($rule)) {
        throw "AGENTS.md 缺少总体规则：$rule"
    }
}

$ruleCount = ([regex]::Matches($content, '(?m)^- .+$')).Count
if ($ruleCount -lt 12) {
    throw "AGENTS.md 总体规则数量不足，实际为 $ruleCount 条。"
}

Write-Host "AGENTS.md 检查通过：$ruleCount 条总体规则，关键维护约定完整。"