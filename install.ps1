# Vikas Patel - Agent Skills Installer (PowerShell)
param (
    [string]$Target = "global", # "global", "workspace", or "custom"
    [string]$CustomPath = ""
)

$ErrorActionPreference = "Stop"
$SourceDir = $PSScriptRoot

if ($CustomPath -ne "") {
    $DestDir = $CustomPath
} elseif ($Target -eq "global") {
    $DestDir = Join-Path $HOME ".gemini/config/skills"
} else {
    $DestDir = Join-Path (Get-Location) ".agents/skills"
}

Write-Host "Installing Vikas Patel Agent Skills to: $DestDir" -ForegroundColor Cyan

if (-not (Test-Path $DestDir)) {
    New-Item -ItemType Directory -Path $DestDir -Force | Out-Null
}

$skills = @("frontend-design", "loop-governor", "grounding-verifier", "frontier-harness", "chaos-breaker", "search-harness", "tui-harness")

foreach ($skill in $skills) {
    $srcPath = Join-Path $SourceDir $skill
    $dstPath = Join-Path $DestDir $skill
    if (Test-Path $srcPath) {
        Write-Host "  -> Deploying $skill..." -ForegroundColor Green
        if (-not (Test-Path $dstPath)) { New-Item -ItemType Directory -Path $dstPath -Force | Out-Null }
        Copy-Item -Path "$srcPath\*" -Destination $dstPath -Recurse -Force
    }
}

Write-Host "All agent skills deployed successfully!" -ForegroundColor Green
