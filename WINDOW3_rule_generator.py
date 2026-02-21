"""
WINDOW 3: Dynamic Firewall Rule Generator
Shows rules being created automatically
"""

import time
from src.traffic_monitor import TrafficMonitor
from src.anomaly_detector import AnomalyDetector
from src.rule_engine import RuleEngine

def print_banner():
    print("\033[2J\033[H")  # Clear screen
    print("="*70)
    print("  ⚡ DYNAMIC FIREWALL RULE ENGINE")
    print("="*70)
    print()

print_banner()
print("Initializing rule generation engine...")
time.sleep(1)

# Load components
monitor = TrafficMonitor()
detector = AnomalyDetector()
engine = RuleEngine()

try:
    detector.load_model()
    print("✓ AI Model loaded")
except:
    print("✗ Model not found. Please run FIX_EVERYTHING.py first!")
    exit(1)

traffic = monitor.load_traffic_data()
print(f"✓ Loaded {len(traffic)} traffic samples")
time.sleep(1)

# Detect threats
print("\n🔍 Analyzing traffic for threats...")
time.sleep(1)
threats = detector.detect_threats(traffic)
print(f"✓ Detected {len(threats)} threats")
time.sleep(1)

# Generate rules
print("\n" + "="*70)
print("  GENERATING FIREWALL RULES")
print("="*70)
print()

for i, threat in enumerate(threats, 1):
    print(f"[{i}/{len(threats)}] Processing threat from {threat['src_ip']}...")
    
    # Determine action
    if threat['severity'] == 'HIGH':
        action = 'BLOCK'
        duration = '48 hours'
        color = '\033[91m'  # Red
    elif threat['severity'] == 'MEDIUM':
        action = 'BLOCK'
        duration = '24 hours'
        color = '\033[93m'  # Yellow
    else:
        action = 'LOG'
        duration = '12 hours'
        color = '\033[92m'  # Green
    
    reset = '\033[0m'
    
    print(f"  {color}Severity: {threat['severity']}{reset}")
    print(f"  Threat Score: {threat['threat_score']:.1f}/100")
    print(f"  Action: {action}")
    print(f"  Duration: {duration}")
    
    # Create rule
    rule = engine.create_rule(threat, action=action)
    
    print(f"  ✓ Created: {rule['rule_id']}")
    print()
    
    time.sleep(0.5)

# Save rules
engine.save_rules()

# Show summary
print("="*70)
print("  RULE GENERATION COMPLETE")
print("="*70)
print()

stats = engine.get_rule_statistics()
print(f"📊 Statistics:")
print(f"  Total Rules Created: {stats['total_rules']}")
print(f"  Blocked IPs: {stats['blocked_ips']}")
print(f"  High Severity: {stats['rules_by_severity'].get('HIGH', 0)}")
print(f"  Medium Severity: {stats['rules_by_severity'].get('MEDIUM', 0)}")
print(f"  Low Severity: {stats['rules_by_severity'].get('LOW', 0)}")

print("\n" + "="*70)
print("  EXPORTING RULES")
print("="*70)
print()

# Export to iptables
iptables_rules = engine.export_rules('iptables')
print("✓ Exported to iptables format:")
print()
print(iptables_rules[:500] + "...")

print("\n" + "="*70)
print("  ✓ RULES READY FOR DEPLOYMENT")
print("="*70)
print("\n💡 Rules can be deployed to production firewalls!")
print("💡 All actions logged for compliance!")
