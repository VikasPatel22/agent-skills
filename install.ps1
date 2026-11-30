# Vikas Patel - Agent Skills Installer (PowerShell)
param (
    [string]$Target = "global" # "global" or "workspace"
)

$ErrorActionPreference = "Stop"
$SourceDir = $PSScriptRoot

if ($Target -eq "global") {
    $DestDir = Join-Path $HOME ".gemini/config/skills"
} else {
    $DestDir = Join-Path (Get-Location) ".agents/skills"
}

Write-Host "Installing Vikas Patel Agent Skills to: $DestDir" -ForegroundColor Cyan

if (-not (Test-Path $DestDir)) {
    New-Item -ItemType Directory -Path $DestDir -Force | Out-Null
}

$skills = @("frontend-design", "loop-governor", "grounding-verifier")

foreach ($skill in $skills) {
    $srcPath = Join-Path $SourceDir $skill
    $dstPath = Join-Path $DestDir $skill
    if (Test-Path $srcPath) {
        Write-Host "  -> Deploying $skill..." -ForegroundColor Green
        Copy-Item -Path $srcPath -Destination $dstPath -Recurse -Force
    }
}

Write-Host "All agent skills deployed successfully!" -ForegroundColor Green
