@echo off
setlocal
cd /d "%~dp0"
echo 1. Recent UAV papers - arXiv - last 12 months
echo 2. [Archive mode] Offline V3 literature replay
echo 3. Recent papers - local reviewed collection
echo 4. [Archive mode] Search patents and inspect claims
echo 5. [Archive mode] CPU semantic ranking - downloads MiniLM on first use
echo 6. [Archive mode] Open interactive evidence desk - no installation needed
echo 7. Recent papers with local Qwen - first run downloads about 1.2 GB
echo 8. Recent local papers with Qwen - requires cached model and runtime
choice /c 12345678 /n /m "Select 1-8: "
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
if "%MODE%"=="7" goto llmlive
if "%MODE%"=="8" goto llm
if "%MODE%"=="5" goto semantic
if "%MODE%"=="4" goto patents
if "%MODE%"=="3" goto seed
if "%MODE%"=="2" goto replay
if not "%MODE%"=="1" exit /b 1
"%PY%" -X utf8 course\agent.py --online
goto done
:llmlive
"%PY%" -X utf8 course\agent.py --llm --download-llm --search-live
goto done
:llm
"%PY%" -X utf8 course\agent.py --llm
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
