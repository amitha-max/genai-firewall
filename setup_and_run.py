"""
Complete Setup and Start Script
Runs everything needed for the demo
"""

import os
import sys

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

print_header("GenAI SecureShield - Complete Setup")

# Step 1: Generate traffic data
print_header("STEP 1: Generating Traffic Data")
from src.traffic_monitor import TrafficMonitor
monitor = TrafficMonitor()
traffic = monitor.save_traffic_data()
print(f"✓ Generated {len(traffic)} traffic samples")

# Step 2: Train anomaly detector
print_header("STEP 2: Training AI Model")
from src.anomaly_detector import AnomalyDetector
detector = AnomalyDetector()
X, y = detector.extract_features(traffic)
split_idx = int(0.8 * len(X))
X_train = X[:split_idx]
detector.train(X_train)
detector.save_model()
print("✓ Model trained and saved")

# Step 3: Detect threats
print_header("STEP 3: Detecting Threats")
threats = detector.detect_threats(traffic)
print(f"✓ Detected {len(threats)} threats")

if threats:
    print("\nSample Threats:")
    for threat in threats[:5]:
        print(f"  • {threat['src_ip']} -> {threat['dst_ip']}:{threat['dst_port']} [{threat['severity']}]")

# Step 4: Setup Zero Trust
print_header("STEP 4: Setting Up Zero Trust")
from src.zero_trust import ZeroTrust
zt = ZeroTrust()
zt.register_user('admin', 'admin123', role='admin')
zt.register_user('analyst', 'analyst123', role='analyst')
zt.set_access_policy('admin', 'firewall_rules', 'read', True)
zt.set_access_policy('admin', 'firewall_rules', 'write', True)
zt.set_access_policy('analyst', 'firewall_rules', 'read', True)
zt.save_state()
print("✓ Zero Trust configured")

# Summary
print_header("✓ SETUP COMPLETE!")
print("Everything is ready! Now run:\n")
print("    python src\\dashboard_app.py")
print("\nThen open: http://localhost:5000")
print("Login: admin / admin123")
print("\n" + "="*70)
