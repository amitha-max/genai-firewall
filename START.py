"""
SIMPLE STARTUP - Run this to start everything
"""

print("="*70)
print("  Starting GenAI SecureShield...")
print("="*70)

# Step 1: Setup data
print("\n[1/3] Setting up data...")
from src.traffic_monitor import TrafficMonitor
monitor = TrafficMonitor()
try:
    monitor.load_traffic_data()
    print("      ✓ Data loaded")
except:
    monitor.save_traffic_data()
    print("      ✓ Data generated")

# Step 2: Setup users
print("\n[2/3] Setting up users...")
from src.zero_trust import ZeroTrust
zt = ZeroTrust()
try:
    zt.load_state()
    print("      ✓ Users loaded")
except:
    zt.register_user('admin', 'admin123', role='admin')
    zt.register_user('analyst', 'analyst123', role='analyst')
    zt.set_access_policy('admin', 'firewall_rules', 'read', True)
    zt.set_access_policy('admin', 'firewall_rules', 'write', True)
    zt.save_state()
    print("      ✓ Users created")

# Step 3: Start server
print("\n[3/3] Starting web server...")
print("\n" + "="*70)
print("  ✓ READY!")
print("="*70)
print("\nOpen your browser and go to:")
print("  http://localhost:5000")
print("\nLogin with:")
print("  Username: admin")
print("  Password: admin123")
print("\n" + "="*70 + "\n")

# Start Flask
import os
os.system('python src\\dashboard_app.py')
