# scripts/test.ps1
param([string]$venvDir = ".venv")

$env:PATH = "$PWD\$venvDir\Scripts;" + $env:PATH
Write-Host "Installing test requirements..."
pip install -r requirements.txt
Write-Host "Running pytest..."
pytest -q
