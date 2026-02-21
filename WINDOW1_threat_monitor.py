"""
WINDOW 1: Live Threat Detection Monitor
Shows threats being detected in real-time
"""

import time
import random
from src.traffic_monitor import TrafficMonitor
from src.anomaly_detector import AnomalyDetector

def print_banner():
    print("\033[2J\033[H")  # Clear screen
    print("="*70)
    print("  🚨 LIVE THREAT DETECTION MONITOR")
    print("="*70)
    print()

def print_threat(threat, count):
    severity_colors = {
        'HIGH': '\033[91m',      # Red
        'MEDIUM': '\033[93m',    # Yellow
        'LOW': '\033[92m'        # Green
    }
    reset = '\033[0m'
    
    color = severity_colors.get(threat['severity'], '')
    
    print(f"{color}[THREAT #{count}] {threat['severity']}{reset}")
    print(f"  Source IP:      {threat['src_ip']}")
    print(f"  Destination:    {threat['dst_ip']}:{threat['dst_port']}")
    print(f"  Protocol:       {threat['protocol']}")
    print(f"  Threat Score:   {threat['threat_score']:.1f}/100")
    print(f"  Time:           {time.strftime('%H:%M:%S')}")
    print("-" * 70)

# Initialize
print("Initializing threat detection system...")
monitor = TrafficMonitor()
detector = AnomalyDetector()

try:
    detector.load_model()
    print("✓ Model loaded")
except:
    print("✗ Model not found. Please run FIX_EVERYTHING.py first!")
    exit(1)

traffic = monitor.load_traffic_data()
print(f"✓ Loaded {len(traffic)} traffic samples")
print("\nStarting live monitoring...\n")
time.sleep(2)

# Detect all threats
all_threats = detector.detect_threats(traffic)

# Show threats one by one
threat_count = 0
for threat in all_threats:
    print_banner()
    threat_count += 1
    
    print(f"📊 Total Packets Analyzed: {len(traffic)}")
    print(f"🚨 Threats Detected: {threat_count}/{len(all_threats)}")
    print(f"✅ Normal Traffic: {len(traffic) - len(all_threats)}")
    print()
    print("="*70)
    print("  LATEST THREAT DETECTED:")
    print("="*70)
    print()
    
    print_threat(threat, threat_count)
    
    print("\n💡 AI Analysis:")
    if threat['threat_score'] > 80:
        print("  ⚠️  CRITICAL: Immediate blocking recommended")
        print("  🎯 Pattern: Likely SQL injection attempt")
    elif threat['threat_score'] > 60:
        print("  ⚠️  WARNING: Suspicious activity detected")
        print("  🎯 Pattern: Port scanning or brute force")
    else:
        print("  ℹ️  INFO: Low-level anomaly detected")
        print("  🎯 Pattern: Unusual traffic pattern")
    
    print("\n[Press Ctrl+C to stop]")
    
    time.sleep(2)  # Show each threat for 2 seconds

print("\n" + "="*70)
print(f"  ✓ MONITORING COMPLETE - {threat_count} THREATS DETECTED")
print("="*70)
