@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || goto failed
set "EXE=python"
if not "%~1"=="" set "EXE=%~1"
"%EXE%" -B -c "import sys;print('Install into:',sys.executable,sys.version.split()[0])" || goto failed
echo If this is not the Python you use, close this window.
echo You can also run install_here.py directly from your editor.
choice /C YN /N /M "Install PINNSOLVE in this Python? [Y/N] "
if errorlevel 2 exit /b 0
if errorlevel 1 goto install
goto failed
:install
"%EXE%" -B "%~dp0install_here.py" > "%~dp0install.log" 2>&1
if errorlevel 1 goto failedlog
type "%~dp0install.log"
echo Installation and offline engine check passed.
pause
exit /b 0
:failedlog
type "%~dp0install.log"
:failed
echo Installation failed. Run install_here.py from your usual Python and check the messages above.
pause
exit /b 1
