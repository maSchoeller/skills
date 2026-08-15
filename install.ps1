<#
.SYNOPSIS
    Installiert alle Skills aus diesem Repo global in die angegebenen Agents.

.DESCRIPTION
    Wrapper um `npx skills add`. Standardmäßig werden alle Skills in diesem
    Repo für Claude Code, Codex und GitHub Copilot CLI global installiert.

.EXAMPLE
    ./install.ps1
    ./install.ps1 -Agents claude-code,codex
    ./install.ps1 -Skill elkw-app-ui -Agents claude-code
#>
param(
    [string[]]$Agents = @("claude-code", "codex", "github-copilot"),
    [string]$Skill = $null
)

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$agentArgs = $Agents | ForEach-Object { "-a"; $_ }

$cmdArgs = @("skills@latest", "add", $repoRoot, "-g") + $agentArgs
if ($Skill) {
    $cmdArgs += @("--skill", $Skill)
}

Write-Host "npx $($cmdArgs -join ' ')" -ForegroundColor Cyan
npx @cmdArgs
