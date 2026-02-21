"""
WINDOW 4: Zero Trust Security Monitor
Shows authentication and access control in action
"""

import time
import random
from src.zero_trust import ZeroTrust

def print_banner():
    print("\033[2J\033[H")  # Clear screen
    print("="*70)
    print("  🔐 ZERO TRUST SECURITY MONITOR")
    print("="*70)
    print()

print_banner()
print("Initializing Zero Trust architecture...")
time.sleep(1)

# Initialize Zero Trust
zt = ZeroTrust()
try:
    zt.load_state()
    print("✓ Zero Trust state loaded")
except:
    print("Setting up Zero Trust...")
    zt.register_user('admin', 'admin123', role='admin')
    zt.register_user('analyst', 'analyst123', role='analyst')
    zt.register_user('viewer', 'viewer123', role='viewer')
    zt.save_state()
    print("✓ Users created")

time.sleep(1)

# Set policies
print("\n" + "="*70)
print("  CONFIGURING ACCESS POLICIES")
print("="*70)
print()

policies = [
    ('admin', 'firewall_rules', 'read', True),
    ('admin', 'firewall_rules', 'write', True),
    ('admin', 'system_config', 'write', True),
    ('analyst', 'firewall_rules', 'read', True),
    ('analyst', 'firewall_rules', 'write', False),
    ('viewer', 'firewall_rules', 'read', True),
    ('viewer', 'firewall_rules', 'write', False),
]

for role, resource, action, allowed in policies:
    zt.set_access_policy(role, resource, action, allowed)
    status = "✓ ALLOW" if allowed else "✗ DENY"
    print(f"{status} | {role:10s} | {action:5s} | {resource}")
    time.sleep(0.3)

time.sleep(1)

# Simulate authentication attempts
print("\n" + "="*70)
print("  AUTHENTICATION ATTEMPTS")
print("="*70)
print()

users = [
    ('admin', 'admin123', '192.168.1.100', True),
    ('analyst', 'analyst123', '192.168.1.101', True),
    ('hacker', 'password123', '192.168.1.200', False),
    ('admin', 'wrongpass', '192.168.1.100', False),
    ('viewer', 'viewer123', '192.168.1.102', True),
]

sessions = []

for username, password, ip, should_succeed in users:
    print(f"[{time.strftime('%H:%M:%S')}] Login attempt:")
    print(f"  Username: {username}")
    print(f"  From IP:  {ip}")
    
    success, token = zt.authenticate(username, password, ip)
    
    if success:
        print(f"  Status:   \033[92m✓ AUTHENTICATED\033[0m")
        print(f"  Token:    {token[:20]}...")
        sessions.append((username, token))
    else:
        print(f"  Status:   \033[91m✗ FAILED\033[0m")
        print(f"  Reason:   Invalid credentials")
    
    print()
    time.sleep(1)

# Show active sessions
print("="*70)
print("  ACTIVE SESSIONS")
print("="*70)
print()

active = zt.get_active_sessions()
for i, session in enumerate(active, 1):
    print(f"Session #{i}:")
    print(f"  User:     {session['username']}")
    print(f"  Role:     {session['role']}")
    print(f"  IP:       {session['ip_address']}")
    print(f"  Started:  {session['created_at'][:19]}")
    print()

time.sleep(2)

# Simulate access control
print("="*70)
print("  ACCESS CONTROL CHECKS")
print("="*70)
print()

if sessions:
    for username, token in sessions[:3]:
        print(f"User '{username}' attempting actions:")
        
        # Try to read
        can_read = zt.authorize(token, 'firewall_rules', 'read')
        status_read = "\033[92m✓ GRANTED\033[0m" if can_read else "\033[91m✗ DENIED\033[0m"
        print(f"  READ firewall_rules:  {status_read}")
        
        # Try to write
        can_write = zt.authorize(token, 'firewall_rules', 'write')
        status_write = "\033[92m✓ GRANTED\033[0m" if can_write else "\033[91m✗ DENIED\033[0m"
        print(f"  WRITE firewall_rules: {status_write}")
        
        print()
        time.sleep(1)

# Show audit log
print("="*70)
print("  AUDIT LOG (Last 10 Events)")
print("="*70)
print()

audit = zt.get_audit_log(limit=10)
for event in audit[-10:]:
    timestamp = event['timestamp'][:19]
    event_type = event['event_type']
    username = event['username']
    action = event['action']
    
    if 'SUCCESS' in event_type or 'GRANTED' in event_type:
        color = '\033[92m'  # Green
    elif 'FAILED' in event_type or 'DENIED' in event_type:
        color = '\033[91m'  # Red
    else:
        color = '\033[93m'  # Yellow
    
    print(f"[{timestamp}] {color}{event_type:20s}\033[0m | {username:10s} | {action}")
    time.sleep(0.3)

print("\n" + "="*70)
print("  ✓ ZERO TRUST ACTIVE")
print("="*70)
print("\n💡 All access verified and logged!")
print("💡 'Never trust, always verify' enforced!")
