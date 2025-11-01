# scripts/build.ps1
param(
    [string]$venvDir = ".venv"
)

Write-Host "Creating venv..."
python -m venv $venvDir
& $venvDir\Scripts\pip.exe install --upgrade pip
& $venvDir\Scripts\pip.exe install -r app\requirements.txt
Write-Host "Build step finished."
