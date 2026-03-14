# Download a Windows-compatible winutils.exe for use with PySpark on Windows.
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File .\scripts\setup_winutils.ps1
#
# After running this script, set HADOOP_HOME in your session (or permanently):
#   $env:HADOOP_HOME = "<path-to-repo>\hadoop"
#   setx HADOOP_HOME "<path-to-repo>\hadoop"

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path "$(Join-Path $PSScriptRoot "..")"
$hadoopDir = Join-Path $repoRoot "hadoop"
$binDir = Join-Path $hadoopDir "bin"

if (-Not (Test-Path $binDir)) {
    New-Item -ItemType Directory -Path $binDir | Out-Null
}

$winutilsUrls = @(
    "https://github.com/steveloughran/winutils/raw/master/hadoop-3.3.4/bin/winutils.exe",
    "https://github.com/kontext-tech/winutils/raw/master/hadoop-3.3.4/bin/winutils.exe"
)
$target = Join-Path $binDir "winutils.exe"

$success = $false
foreach ($url in $winutilsUrls) {
    Write-Host "Attempting download from: $url"
    try {
        Invoke-WebRequest -Uri $url -OutFile $target -UseBasicParsing
        $success = $true
        break
    } catch {
        Write-Host "Download failed from $url" -ForegroundColor Yellow
        Write-Host $_.Exception.Message -ForegroundColor Yellow
    }
}

if (-not $success) {
    Write-Host "\nUnable to download winutils.exe automatically." -ForegroundColor Red
    Write-Host "Please download it manually and place it at: $target" -ForegroundColor Red
    Write-Host "Example download page: https://github.com/steveloughran/winutils" -ForegroundColor Yellow
    exit 1
}

Write-Host "Download complete."
Write-Host "In this PowerShell session, set HADOOP_HOME like this:"
Write-Host "  `$env:HADOOP_HOME = '$hadoopDir'"
Write-Host "To set it permanently (for future sessions):"
Write-Host "  setx HADOOP_HOME '$hadoopDir'"
