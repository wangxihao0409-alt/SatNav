@echo off
setlocal
cd /d "%~dp0"
set "PY=python"
if exist ".venv\Scripts\python.exe" set "PY=.venv\Scripts\python.exe"
"%PY%" -c "import requests" >nul 2>&1
if errorlevel 1 (
  echo Python with requests is required. See report.md.
  pause
  exit /b 1
)
echo 1. Online search - Crossref and OpenAlex
echo 2. Offline review - replay archived literature
echo 3. Offline seed and patent notes
choice /c 123 /n /m "Select 1, 2 or 3: "
if errorlevel 3 goto seed
if errorlevel 2 goto replay
"%PY%" -X utf8 course\agent.py --online
goto done
:replay
"%PY%" -X utf8 course\agent.py --replay course\iterations\v3\20261228T092646Z-23597451
goto done
:seed
"%PY%" -X utf8 course\agent.py
:done
if errorlevel 1 (
  echo Search failed. See messages above.
  pause
  exit /b 1
)
echo Open review.md inside the run directory shown above.
start "" explorer.exe "%CD%\course\iterations\runs"
pause
