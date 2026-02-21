"""
Test Threat Detection - Verify Everything Works
"""

from src.anomaly_detector import AnomalyDetector
from src.traffic_monitor import TrafficMonitor

print("="*60)
print("Testing Threat Detection")
print("="*60)

# Load components
print("\n[1] Loading traffic monitor...")
monitor = TrafficMonitor()

print("[2] Loading anomaly detector...")
detector = AnomalyDetector()

print("[3] Loading trained model...")
try:
    detector.load_model()
    print("    ✓ Model loaded successfully")
except:
    print("    ✗ Model not found, training now...")
    traffic = monitor.load_traffic_data()
    X, y = detector.extract_features(traffic)
    split_idx = int(0.8 * len(X))
    X_train = X[:split_idx]
    detector.train(X_train)
    detector.save_model()
    print("    ✓ Model trained and saved")

print("[4] Loading traffic data...")
traffic = monitor.load_traffic_data()
print(f"    ✓ Loaded {len(traffic)} packets")

print("[5] Detecting threats...")
threats = detector.detect_threats(traffic)
print(f"    ✓ Detected {len(threats)} threats")

print("\n" + "="*60)
print(f"RESULTS: Found {len(threats)} Threats")
print("="*60)

if threats:
    print("\nTop 10 Threats:")
    for i, threat in enumerate(threats[:10], 1):
        print(f"{i}. {threat['src_ip']} -> {threat['dst_ip']}:{threat['dst_port']}")
        print(f"   Score: {threat['threat_score']:.1f} | Severity: {threat['severity']}")
else:
    print("\nNo threats detected!")

print("\n" + "="*60)
print("✓ Test Complete!")
print("="*60)
print("\nNow refresh your browser dashboard!")
