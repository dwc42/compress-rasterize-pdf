$ErrorActionPreference = "Stop"

$python = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
$output = Join-Path $PSScriptRoot "requirements.txt"

$packages = & $python -m pip freeze
[System.IO.File]::WriteAllLines($output, $packages, [System.Text.UTF8Encoding]::new($false))

Write-Host "Saved $output"
