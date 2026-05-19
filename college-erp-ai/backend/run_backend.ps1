$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Virtual environment not found. Creating .venv..."
    python -m venv .venv
}

Write-Host "Starting Engineering College ERP API on http://127.0.0.1:8001"
Write-Host "Swagger docs: http://127.0.0.1:8001/docs"

.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8001
