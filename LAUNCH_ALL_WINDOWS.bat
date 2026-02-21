@echo off
echo ============================================================
echo   GenAI SecureShield - Multi-Window Demo Launcher
echo ============================================================
echo.
echo This will open 6 windows for your demo:
echo   1. Threat Detection Monitor
echo   2. GAN Training Visualization
echo   3. Rule Generation Engine
echo   4. Zero Trust Monitor
echo   5. System Statistics
echo   6. Web Dashboard
echo.
echo Press any key to launch all windows...
pause > nul

echo.
echo Launching windows...
echo.

REM Launch Window 1: Threat Monitor
start "Window 1: Threat Detection" cmd /k "python WINDOW1_threat_monitor.py"
timeout /t 2 > nul

REM Launch Window 2: GAN Training
start "Window 2: GAN Training" cmd /k "python WINDOW2_gan_training.py"
timeout /t 2 > nul

REM Launch Window 3: Rule Generator
start "Window 3: Rule Generator" cmd /k "python WINDOW3_rule_generator.py"
timeout /t 2 > nul

REM Launch Window 4: Zero Trust
start "Window 4: Zero Trust" cmd /k "python WINDOW4_zero_trust.py"
timeout /t 2 > nul

REM Launch Window 5: System Stats
start "Window 5: System Stats" cmd /k "python WINDOW5_system_stats.py"
timeout /t 2 > nul

REM Launch Dashboard
start "Dashboard Server" cmd /k "python src\dashboard_app.py"
timeout /t 3 > nul

REM Open browser
start http://localhost:5000

echo.
echo ============================================================
echo   All windows launched!
echo ============================================================
echo.
echo Web Dashboard: http://localhost:5000
echo Login: admin / admin123
echo.
echo Press any key to close this window...
pause > nul
