@echo off
setlocal EnableExtensions DisableDelayedExpansion
"%~dp0..\brain\python\python.exe" -I -B -m freefall.windows_console
exit /b %errorlevel%
