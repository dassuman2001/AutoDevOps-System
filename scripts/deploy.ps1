# scripts/deploy.ps1
param([string]$venvDir = ".venv", [string]$deployDir = "C:\devops-mini\deploy")

$env:PATH = "$PWD\$venvDir\Scripts;" + $env:PATH

Write-Host "Creating deploy directory: $deployDir"
if (!(Test-Path $deployDir)) { New-Item -ItemType Directory -Path $deployDir | Out-Null }

Write-Host "Copying files..."
Copy-Item -Path ".\app\*" -Destination $deployDir -Recurse -Force

Write-Host "Logging deployment to DB..."
python .\scripts\log_to_db.py "deploy" "success" 0.5

Write-Host "Starting app with waitress (background)..."
# Note: to actually run background on Windows, you'd normally create a service (or use NSSM).
# For demo we just show the command to run:
Write-Host "To start the app manually run:"
Write-Host "  & `"$deployDir\..\.venv\Scripts\python.exe`" `"$deployDir\app.py`""
