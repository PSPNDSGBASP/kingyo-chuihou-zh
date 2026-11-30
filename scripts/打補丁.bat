@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set PY=
where py >nul 2>nul && set PY=py -3
if "%PY%"=="" (
  where python >nul 2>nul && set PY=python
)
if "%PY%"=="" (
  echo.
  echo   搵唔到 Python 3。
  echo   請安裝 Python 3 (https://www.python.org/downloads/windows/)
  echo   或者用 patches\ips_tool.py 自行打補丁。
  echo.
  pause
  exit /b 1
)

echo.
echo   ==== 《金魚注意報！飛出吧！遊戲學園》漢化補丁工具 (TC v1.5) ====
echo.
if "%~1"=="" (
  set BASE=
  set /p BASE=請輸入原版 ROM 完整路徑（可拖檔案入嚟）:
) else (
  set BASE=%~1
)
if "%BASE%"=="" (
  echo   冇指定原版 ROM，掰啦。
  pause
  exit /b 1
)
if not exist "%BASE%" (
  echo   搵唔到：%BASE%
  pause
  exit /b 1
)

if not exist "..\roms" mkdir "..\roms"

echo.
echo   正在打補丁（會自動把 2MB 原版擴容到 4MB 再套用 IPS）...
%PY% ips_tool.py apply "%BASE%" "Kingyo_TC_v1.5.ips" "..\roms\kingyo_tc.sfc"
if errorlevel 1 (
  echo.
  echo   補丁失敗。請檢查原版 ROM 係咪乾淨嘅日版 2MB 檔
  echo   （CRC32 應該係 c819109c）。
  pause
  exit /b 1
)

echo.
echo   搞掂！已經寫入：..\roms\kingyo_tc.sfc
echo   依家可以雙擊 開始遊戲.bat 開始遊戲。
echo.
pause
endlocal
