[CmdletBinding()]
param(
    [switch]$NoFonts,
    [switch]$NoCli,
    [switch]$NoRemotion,
    [switch]$Codex
)

$ErrorActionPreference = 'Stop'
$Stamp = Get-Date -Format 'yyyyMMddHHmmss'
$InstallId = [guid]::NewGuid().ToString('N')
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProfileRoot = [Environment]::GetFolderPath('UserProfile')
if ([string]::IsNullOrWhiteSpace($ProfileRoot)) { $ProfileRoot = $HOME }

$FormaRoot = Join-Path $ProfileRoot '.forma'
$FormaSkills = Join-Path $FormaRoot 'skills'
$ClaudeRoot = Join-Path $ProfileRoot '.claude'
$ClaudeSkills = Join-Path $ClaudeRoot 'skills'
$CodexSkills = Join-Path (Join-Path $ProfileRoot '.codex') 'skills'
$SourceSkills = Join-Path $Here 'skills'

function Backup-ExistingPath([string]$Path) {
    if (Test-Path -LiteralPath $Path) {
        $backup = "$Path.bak-$Stamp"
        Move-Item -LiteralPath $Path -Destination $backup
        Write-Host "  backed up $Path -> $backup"
    }
}

function Remove-PreviousFormaLink([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $item = Get-Item -LiteralPath $Path -Force
    if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0 -and
        (Test-Path -LiteralPath (Join-Path $Path '.forma-pack-install-id'))) {
        Remove-Item -LiteralPath $Path -Force
    }
}

function Add-FormaJunction([string]$Link, [string]$Target) {
    Remove-PreviousFormaLink $Link
    if (Test-Path -LiteralPath $Link) { Backup-ExistingPath $Link }
    New-Item -ItemType Junction -Path $Link -Target $Target | Out-Null
}

if (-not (Test-Path -LiteralPath $SourceSkills -PathType Container)) {
    throw "Could not find the package skills folder at $SourceSkills. Run install.ps1 from the extracted Forma pack."
}

New-Item -ItemType Directory -Force -Path $FormaRoot, $FormaSkills, $ClaudeSkills, (Join-Path $FormaRoot 'benchmarks') | Out-Null
$SkillNames = @()
Write-Host "== Installing skills into $FormaSkills"
foreach ($source in (Get-ChildItem -LiteralPath $SourceSkills -Directory)) {
    $name = $source.Name
    $SkillNames += $name
    $formaTarget = Join-Path $FormaSkills $name
    $claudeTarget = Join-Path $ClaudeSkills $name

    Backup-ExistingPath $formaTarget
    Copy-Item -LiteralPath $source.FullName -Destination $formaTarget -Recurse
    Set-Content -LiteralPath (Join-Path $formaTarget '.forma-pack-install-id') -Value $InstallId -Encoding ASCII
    Add-FormaJunction $claudeTarget $formaTarget

    if ($Codex) {
        New-Item -ItemType Directory -Force -Path $CodexSkills | Out-Null
        Add-FormaJunction (Join-Path $CodexSkills $name) $formaTarget
    }
}

Write-Host '== Installing configuration'
$preferences = Join-Path $FormaRoot 'editorial-preferences.json'
if (-not (Test-Path -LiteralPath $preferences)) {
    Copy-Item -LiteralPath (Join-Path $Here 'templates/editorial-preferences.json') -Destination $preferences
}
Copy-Item -LiteralPath (Join-Path $Here 'templates/HOST.md') -Destination (Join-Path $FormaRoot 'HOST.md') -Force
Copy-Item -LiteralPath (Join-Path $Here 'templates/benchmark-template.md') -Destination (Join-Path $FormaRoot 'benchmarks') -Force
$FormaBin = Join-Path $FormaRoot 'bin'
New-Item -ItemType Directory -Force -Path $FormaBin | Out-Null
Copy-Item -LiteralPath (Join-Path $Here 'bin/configure_credentials.py') -Destination $FormaBin -Force

$claudeFile = Join-Path $ClaudeRoot 'CLAUDE.md'
if (-not (Test-Path -LiteralPath $claudeFile)) { New-Item -ItemType File -Path $claudeFile | Out-Null }
$claudeText = [IO.File]::ReadAllText($claudeFile)
if ($claudeText -notmatch 'FORMA-BEGIN') {
    $snippet = [IO.File]::ReadAllText((Join-Path $Here 'templates/CLAUDE-snippet.md'))
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    [IO.File]::AppendAllText($claudeFile, [Environment]::NewLine + $snippet, $utf8)
    Write-Host "  added Forma block to $claudeFile"
}

$manifest = [ordered]@{
    installId = $InstallId
    skillNames = $SkillNames
    codex = [bool]$Codex
}
ConvertTo-Json -InputObject $manifest -Depth 4 |
    Set-Content -LiteralPath (Join-Path $FormaRoot 'install-manifest.json') -Encoding UTF8

if (-not $NoFonts) {
    Write-Host '== Installing fonts for the current Windows user'
    $fontSource = Join-Path $Here 'fonts'
    $fontTarget = Join-Path $env:LOCALAPPDATA 'Microsoft/Windows/Fonts'
    $fontLicenses = Join-Path $FormaRoot 'fonts-licenses'
    New-Item -ItemType Directory -Force -Path $fontTarget, $fontLicenses | Out-Null
    $fontRegistry = 'HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts'
    New-Item -Path $fontRegistry -Force | Out-Null

    foreach ($font in (Get-ChildItem -LiteralPath $fontSource -File | Where-Object { $_.Extension -match '^\.(ttf|otf|ttc)$' })) {
        $destination = Join-Path $fontTarget $font.Name
        if (-not (Test-Path -LiteralPath $destination)) { Copy-Item -LiteralPath $font.FullName -Destination $destination }
        $format = if ($font.Extension -eq '.otf') { 'OpenType' } else { 'TrueType' }
        New-ItemProperty -Path $fontRegistry -Name "$($font.BaseName) ($format)" -Value $destination -PropertyType String -Force | Out-Null
    }
    $licenseSource = Join-Path $fontSource 'licenses'
    if (Test-Path -LiteralPath $licenseSource) {
        Get-ChildItem -LiteralPath $licenseSource -File | ForEach-Object {
            $destination = Join-Path $fontLicenses $_.Name
            if (-not (Test-Path -LiteralPath $destination)) { Copy-Item -LiteralPath $_.FullName -Destination $destination }
        }
    }
    Write-Host '  Fonts are installed for this Windows user. Restart apps to make them available.'
}

Write-Host '== Checking tools'
$missing = @()
foreach ($tool in @('ffmpeg', 'ffprobe')) {
    if (Get-Command $tool -ErrorAction SilentlyContinue) { Write-Host "  ok  $tool" }
    else { Write-Host "  MISSING $tool (install FFmpeg and add it to PATH)"; $missing += $tool }
}

$node = Get-Command node -ErrorAction SilentlyContinue
$nodeVersion = $null
if ($node) {
    $nodeText = (& $node.Source --version 2>$null | Out-String).Trim().TrimStart('v')
    if ([version]::TryParse($nodeText, [ref]$nodeVersion) -and $nodeVersion.Major -ge 22) { Write-Host "  ok  Node.js $nodeText" }
    else { Write-Host '  MISSING Node.js 22+ (install from https://nodejs.org)'; $missing += 'Node.js 22+' }
} else { Write-Host '  MISSING Node.js 22+ (install from https://nodejs.org)'; $missing += 'Node.js 22+' }

$pythonVersion = $null
$pythonCandidates = @(
    @{ Command = 'py'; Arguments = @('-3', '--version') },
    @{ Command = 'python'; Arguments = @('--version') }
)
foreach ($candidate in $pythonCandidates) {
    $pythonCommand = Get-Command $candidate.Command -ErrorAction SilentlyContinue
    if (-not $pythonCommand) { continue }
    $candidateText = (& $pythonCommand.Source @($candidate.Arguments) 2>&1 | Out-String).Trim()
    $pythonMatch = [regex]::Match($candidateText, '(\d+\.\d+(?:\.\d+)?)')
    $candidateVersion = $null
    if ($pythonMatch.Success -and [version]::TryParse($pythonMatch.Groups[1].Value, [ref]$candidateVersion) -and $candidateVersion -ge [version]'3.10') {
        $pythonVersion = $candidateVersion
        break
    }
}
if ($pythonVersion) { Write-Host "  ok  Python $($pythonVersion.ToString())" }
else { Write-Host '  MISSING Python 3.10+ (install from https://www.python.org/downloads/windows/)'; $missing += 'Python 3.10+' }

if (-not $NoCli) {
    $npm = Get-Command npm.cmd -ErrorAction SilentlyContinue
    if ($npm -and $nodeVersion -and $nodeVersion.Major -ge 22) {
        Write-Host '== Installing HyperFrames and Remotion command-line tools'
        & $npm.Source install --global hyperframes @remotion/cli remotion
        if ($LASTEXITCODE -ne 0) { Write-Warning 'npm could not install the global tools. Install them later with: npm install --global hyperframes @remotion/cli remotion' }
    } else { Write-Host '  skipped npm global install; install Node.js 22+ and npm first.' }
}

if (-not $NoRemotion) {
    $npx = Get-Command npx.cmd -ErrorAction SilentlyContinue
    if ($npx) {
        Write-Host "== Installing Remotion's official skills"
        & $npx.Source --yes skills add remotion-dev/skills --global --agent claude-code --skill '*' --yes
        if ($LASTEXITCODE -ne 0) { Write-Warning 'Could not fetch them. Later run: npx skills add remotion-dev/skills -g -a claude-code' }
    }
}

Write-Host ''
Write-Host "Done. Forma skills are installed for Claude under $ClaudeRoot."
Write-Host '1. Add your free keys, in your own PowerShell window:  py -3 $HOME\.forma\bin\configure_credentials.py'
Write-Host '2. Start a new Claude Code session and type:  /forma'
if ($missing.Count -gt 0) { Write-Warning ("Install the missing tools before rendering: " + ($missing -join ', ')) }
