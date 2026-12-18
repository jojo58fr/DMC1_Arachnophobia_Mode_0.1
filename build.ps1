$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Test-Path -LiteralPath '.build-venv\Scripts\python.exe')) {
    python -m venv .build-venv
    if ($LASTEXITCODE -ne 0) { throw 'Could not create build environment.' }
}
& .\.build-venv\Scripts\python.exe -m pip install 'pyinstaller==6.22.3'
if ($LASTEXITCODE -ne 0) { throw 'Could not install PyInstaller.' }
& .\.build-venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name Arachnophobia_mode --add-data 'patch.json;.' --distpath dist\Arachnophobia_mode_0.1_PC installer_gui.py
if ($LASTEXITCODE -ne 0) { throw 'Build failed.' }
Copy-Item -LiteralPath README_FR.md,README_EN.md,LISEZ-MOI.txt -Destination dist\Arachnophobia_mode_0.1_PC -Force
$executable = Join-Path $PSScriptRoot 'dist\Arachnophobia_mode_0.1_PC\Arachnophobia_mode.exe'
$testRun = Start-Process -FilePath $executable -ArgumentList '--self-test' -WindowStyle Hidden -Wait -PassThru
if ($testRun.ExitCode -ne 0) { throw 'Bundled executable self-test failed.' }
Compress-Archive -Path 'dist\Arachnophobia_mode_0.1_PC\*' -DestinationPath 'dist\Arachnophobia_mode_0.1_PC.zip' -Force
Write-Host 'Package ready: dist\Arachnophobia_mode_0.1_PC.zip'
