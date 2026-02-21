# 🚀 SIMPLE STARTUP GUIDE

## Run These Commands IN ORDER:

### 1. Setup Everything (ONE TIME ONLY)
```bash
python setup_and_run.py
```
**Wait for it to complete (1-2 minutes)**

---

### 2. Start the Dashboard
```bash
python src\dashboard_app.py
```
**Keep this terminal open!**

---

### 3. Open Browser
Go to: **http://localhost:5000**

---

### 4. Use the Dashboard

**You'll see:**
- Total Packets: 1000
- Threats Detected: ~40-50
- Traffic statistics
- System health

**Click these buttons:**
1. **"Generate Firewall Rules"** - Creates blocking rules
2. **"Export Rules"** - Downloads iptables file

---

## If Dashboard Shows 0 Threats:

### Run this test:
```bash
python test_detection.py
```

This will show you detected threats in terminal.

Then **refresh browser (F5)** and click "Generate Firewall Rules"

---

## Demo Flow:

1. ✅ Show dashboard statistics
2. ✅ Point out detected threats
3. ✅ Click "Generate Firewall Rules"
4. ✅ Show created rules
5. ✅ Click "Export Rules"
6. ✅ Explain AI/GAN technology

---

## Troubleshooting:

**Problem:** Dashboard shows 0 threats
**Solution:** Run `python test_detection.py` then refresh browser

**Problem:** Port 5000 in use
**Solution:** Press CTRL+C and run dashboard again

**Problem:** Import errors
**Solution:** Run `pip install -r requirements.txt`

---

## Login Credentials:
- Username: **admin**
- Password: **admin123**

---

**That's it! You're ready for the hackathon!** 🎉
