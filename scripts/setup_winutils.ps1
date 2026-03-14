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

$winutilsUrl = "https://github.com/steveloughran/winutils/raw/master/hadoop-3.2.1/bin/winutils.exe"
$target = Join-Path $binDir "winutils.exe"

Write-Host "Downloading winutils.exe to $target ..."
Invoke-WebRequest -Uri $winutilsUrl -OutFile $target

Write-Host "Download complete."
Write-Host "In this PowerShell session, set HADOOP_HOME like this:"
Write-Host "  `$env:HADOOP_HOME = '$hadoopDir'"
Write-Host "To set it permanently (for future sessions):"
Write-Host "  setx HADOOP_HOME '$hadoopDir'"
