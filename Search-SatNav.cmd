@echo off
setlocal
cd /d "%~dp0"
echo 1. Online paper search - Crossref and OpenAlex
echo 2. Offline V3 literature replay
echo 3. Background literature and patent notes
echo 4. Search patents and inspect claims
echo 5. CPU semantic ranking - downloads MiniLM on first use
echo 6. Open interactive evidence desk - no installation needed
choice /c 123456 /n /m "Select 1-6: "
set "MODE=%ERRORLEVEL%"
if "%MODE%"=="6" (
  start "" "%CD%\course\iterations\v7\20261228T164305Z-3779eedc\review.html"
  exit /b 0
)
set "PY=python"
if exist ".venv\Scripts\python.exe" set "PY=.venv\Scripts\python.exe"
"%PY%" -c "import requests" >nul 2>&1
if errorlevel 1 (
  echo Python with requests is required. See report.md.
  pause
  exit /b 1
)
if "%MODE%"=="5" goto semantic
if "%MODE%"=="4" goto patents
if "%MODE%"=="3" goto seed
if "%MODE%"=="2" goto replay
if not "%MODE%"=="1" exit /b 1
"%PY%" -X utf8 course\agent.py --online
goto done
:patents
"%PY%" -X utf8 course\agent.py --patents
goto done
:semantic
"%PY%" -c "import onnxruntime, tokenizers, numpy" >nul 2>&1
if errorlevel 1 (
  echo Install optional dependencies with python -m pip install -r course/requirements-semantic.txt
  pause
  exit /b 1
)
"%PY%" -X utf8 course\agent.py --semantic course\iterations\v4\20261228T092950Z-3675f3af --download-model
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
