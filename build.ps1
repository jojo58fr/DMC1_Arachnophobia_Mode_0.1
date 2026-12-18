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
Copy-Item -LiteralPath README.md,README_FR.md,README_EN.md,LISEZ-MOI.txt,LICENSE,NOTICE.md,AI_DISCLOSURE.md,CHANGELOG.md,CONTRIBUTING.md -Destination dist\Arachnophobia_mode_0.1_PC -Force
Copy-Item -LiteralPath docs -Destination dist\Arachnophobia_mode_0.1_PC -Recurse -Force
& .\.build-venv\Scripts\python.exe tools\collect_runtime_licenses.py dist\Arachnophobia_mode_0.1_PC\third-party-licenses
if ($LASTEXITCODE -ne 0) { throw 'Could not collect runtime licenses.' }
$executable = Join-Path $PSScriptRoot 'dist\Arachnophobia_mode_0.1_PC\Arachnophobia_mode.exe'
$testRun = Start-Process -FilePath $executable -ArgumentList '--self-test' -WindowStyle Hidden -Wait -PassThru
if ($testRun.ExitCode -ne 0) { throw 'Bundled executable self-test failed.' }
Compress-Archive -Path 'dist\Arachnophobia_mode_0.1_PC\*' -DestinationPath 'dist\Arachnophobia_mode_0.1_PC.zip' -Force
$digest = (Get-FileHash -LiteralPath 'dist\Arachnophobia_mode_0.1_PC.zip' -Algorithm SHA256).Hash.ToLowerInvariant()
"$digest  Arachnophobia_mode_0.1_PC.zip" | Set-Content -Encoding ascii dist\SHA256SUMS.txt
Write-Host 'Package ready: dist\Arachnophobia_mode_0.1_PC.zip'
