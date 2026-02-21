"""
COMPLETE FIX - Run this to make everything work!
"""

print("="*70)
print("  GenAI SecureShield - Complete Fix & Setup")
print("="*70)

# Step 1: Train the model
print("\n[1/3] Training AI Model...")
from src.traffic_monitor import TrafficMonitor
from src.anomaly_detector import AnomalyDetector

monitor = TrafficMonitor()
detector = AnomalyDetector()

# Load or generate traffic
try:
    traffic = monitor.load_traffic_data()
    print(f"      ✓ Loaded {len(traffic)} traffic samples")
except:
    traffic = monitor.save_traffic_data()
    print(f"      ✓ Generated {len(traffic)} traffic samples")

# Train model
X, y = detector.extract_features(traffic)
split_idx = int(0.8 * len(X))
detector.train(X[:split_idx])
detector.save_model()
print("      ✓ Model trained and saved")

# Step 2: Test detection
print("\n[2/3] Testing Threat Detection...")
threats = detector.detect_threats(traffic[:100])
print(f"      ✓ Detected {len(threats)} threats")

if threats:
    print("\n      Sample Threats:")
    for i, threat in enumerate(threats[:3], 1):
        print(f"      {i}. {threat['src_ip']} -> {threat['dst_ip']}:{threat['dst_port']} [{threat['severity']}]")

# Step 3: Setup Zero Trust
print("\n[3/3] Setting Up Zero Trust...")
from src.zero_trust import ZeroTrust
zt = ZeroTrust()

if not zt.users:
    zt.register_user('admin', 'admin123', role='admin')
    zt.register_user('analyst', 'analyst123', role='analyst')
    zt.set_access_policy('admin', 'firewall_rules', 'read', True)
    zt.set_access_policy('admin', 'firewall_rules', 'write', True)
    zt.set_access_policy('analyst', 'firewall_rules', 'read', True)
    zt.save_state()
    print("      ✓ Users created and policies set")
else:
    print("      ✓ Zero Trust already configured")

# Done!
print("\n" + "="*70)
print("  ✓ SETUP COMPLETE!")
print("="*70)
print("\nNOW RUN:")
print("  python src\\dashboard_app.py")
print("\nThen open browser:")
print("  http://localhost:5000")
print("\nLogin:")
print("  Username: admin")
print("  Password: admin123")
print("\n" + "="*70)
