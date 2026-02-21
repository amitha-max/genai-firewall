@echo off
echo ============================================================
echo GenAI SecureShield - Automated Setup
echo ============================================================
echo.

echo [1/4] Setting up traffic data...
python src\traffic_monitor.py
echo.

echo [2/4] Training AI model...
python src\anomaly_detector.py
echo.

echo [3/4] Testing threat detection...
python test_detection.py
echo.

echo [4/4] Setup complete!
echo.
echo ============================================================
echo Now run: python src\dashboard_app.py
echo Then open: http://localhost:5000
echo Login: admin / admin123
echo ============================================================
pause
