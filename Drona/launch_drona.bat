@echo off
REM Drona Launcher - Simple batch script to start Drona

echo.
echo ================================================================
echo   Welcome to Drona - Your Personal AI Assistant
echo ================================================================
echo.
echo Choose how to launch Drona:
echo.
echo   1) WEB BROWSER (Recommended - Opens in http://localhost:5000)
echo   2) DESKTOP APP (Native window with system tray)
echo   3) MOBILE/TABLET (See instructions for WiFi access)
echo   4) CLI (Original command-line interface)
echo   5) EXIT
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto web
if "%choice%"=="2" goto desktop
if "%choice%"=="3" goto mobile
if "%choice%"=="4" goto cli
if "%choice%"=="5" goto exit
goto invalid

:web
echo.
echo Starting Drona Web Interface...
echo Opening http://localhost:5000 in your browser...
echo.
python app.py
pause
goto end

:desktop
echo.
echo Starting Drona Desktop App...
echo.
python desktop_app.py
pause
goto end

:mobile
echo.
echo To access Drona on mobile/tablet:
echo.
echo 1. First, start the Flask server:
echo    python app.py
echo.
echo 2. Find your computer's IP address:
echo    Open Command Prompt and type: ipconfig
echo    Look for "IPv4 Address" (e.g., 192.168.1.100)
echo.
echo 3. On your phone/tablet (same WiFi):
echo    Open a browser and go to:
echo    http://^<your-ip-address^>:5000
echo.
echo 4. Bookmark it for easy access!
echo.
echo Starting Flask server now...
python app.py
pause
goto end

:cli
echo.
echo Starting Drona CLI...
echo Type 'help' for commands, 'exit' to quit
echo.
python drona.py
pause
goto end

:invalid
echo.
echo Invalid choice. Please enter 1-5.
echo.
goto end

:exit
echo.
echo Goodbye!
echo.
exit /b 0

:end
echo.
pause
