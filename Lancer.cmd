@echo off
cd /d "%~dp0"
if exist "Arachnophobia_mode.exe" (
  start "" "%~dp0Arachnophobia_mode.exe"
  exit /b
)
echo Arachnophobia mode - TakuDev
echo FR: Ouvrez le dossier dist\Arachnophobia_mode_0.1_PC, puis Arachnophobia_mode.exe.
echo EN: Open dist\Arachnophobia_mode_0.1_PC, then Arachnophobia_mode.exe.
pause
