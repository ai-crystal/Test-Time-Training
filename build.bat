@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"

set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (
  where python >nul 2>nul && set "PY=python"
)
if not defined PY (
  if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
    set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
  )
)
if not defined PY (
  echo [error] Python 3 not found. Install Python 3.10+ and retry.
  pause
  exit /b 1
)

%PY% -c "import typst, pypandoc, pymupdf" >nul 2>nul
if errorlevel 1 (
  echo [setup] installing python packages ...
  %PY% -m pip install -r books/build/requirements.txt
  if errorlevel 1 (
    echo [error] failed to install dependencies.
    pause
    exit /b 1
  )
)

echo [check] validating structure and links ...
%PY% books/build/check.py
if errorlevel 1 (
  echo [error] check failed, build stopped.
  pause
  exit /b 1
)

echo [figures] rendering illustrations ...
%PY% books/build/figures.py
if errorlevel 1 (
  echo [error] figure rendering failed.
  pause
  exit /b 1
)

echo [build] beginner ...
%PY% books/build/build.py --book books/beginner
if errorlevel 1 (
  echo [error] build failed: beginner
  pause
  exit /b 1
)

echo [build] mastery ...
%PY% books/build/build.py --book books/mastery
if errorlevel 1 (
  echo [error] build failed: mastery
  pause
  exit /b 1
)

echo.
echo [done] PDFs are in output
 dir output
 pause
endlocal
