[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$Stamp = Get-Date -Format 'yyyyMMddHHmmss'
$ProfileRoot = [Environment]::GetFolderPath('UserProfile')
if ([string]::IsNullOrWhiteSpace($ProfileRoot)) { $ProfileRoot = $HOME }
$FormaRoot = Join-Path $ProfileRoot '.forma'
$FormaSkills = Join-Path $FormaRoot 'skills'
$ManifestPath = Join-Path $FormaRoot 'install-manifest.json'
$ClaudeSkills = Join-Path (Join-Path $ProfileRoot '.claude') 'skills'
$CodexSkills = Join-Path (Join-Path $ProfileRoot '.codex') 'skills'

if (-not (Test-Path -LiteralPath $ManifestPath)) {
    Write-Warning "No Forma install manifest found at $ManifestPath. Nothing was changed."
    exit 0
}

$manifest = Get-Content -LiteralPath $ManifestPath -Raw | ConvertFrom-Json
$installId = [string]$manifest.installId

function Remove-OwnedJunction([string]$Path, [string]$ExpectedInstallId) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $item = Get-Item -LiteralPath $Path -Force
    if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -eq 0) {
        Write-Warning "Leaving non-junction path in place: $Path"
        return
    }
    $marker = Join-Path $Path '.forma-pack-install-id'
    if ((Test-Path -LiteralPath $marker) -and (Get-Content -LiteralPath $marker -Raw).Trim() -eq $ExpectedInstallId) {
        Remove-Item -LiteralPath $Path -Force
        Write-Host "  removed $Path"
    } else { Write-Warning "Leaving junction without this install's marker: $Path" }
}

function Restore-LatestBackup([string]$Target) {
    $parent = Split-Path -Parent $Target
    $name = Split-Path -Leaf $Target
    $backup = Get-ChildItem -LiteralPath $parent -Force -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -like "$name.bak-*" } |
        Sort-Object Name -Descending |
        Select-Object -First 1
    if ($backup -and -not (Test-Path -LiteralPath $Target)) {
        Move-Item -LiteralPath $backup.FullName -Destination $Target
        Write-Host "  restored $Target from $($backup.FullName)"
    }
}

Write-Host '== Removing Forma links from Claude'
foreach ($name in $manifest.skillNames) {
    Remove-OwnedJunction (Join-Path $ClaudeSkills $name) $installId
    Restore-LatestBackup (Join-Path $ClaudeSkills $name)
    if ($manifest.codex) {
        Remove-OwnedJunction (Join-Path $CodexSkills $name) $installId
        Restore-LatestBackup (Join-Path $CodexSkills $name)
    }

    $installedSkill = Join-Path $FormaSkills $name
    $marker = Join-Path $installedSkill '.forma-pack-install-id'
    if ((Test-Path -LiteralPath $marker) -and (Get-Content -LiteralPath $marker -Raw).Trim() -eq $installId) {
        $preserved = "$installedSkill.uninstalled-$Stamp"
        Move-Item -LiteralPath $installedSkill -Destination $preserved
        Write-Host "  preserved installed skill files at $preserved"
        Restore-LatestBackup $installedSkill
    }
}

Remove-Item -LiteralPath $ManifestPath -Force
Write-Host 'Forma links removed. Fonts, preferences, HOST.md, CLAUDE.md, and preserved skill files were left in place.'
