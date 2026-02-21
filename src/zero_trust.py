"""
Zero Trust Module - Identity Verification and Access Control
Implements Zero Trust architecture: "Never trust, always verify"
"""

import hashlib
import secrets
import json
from datetime import datetime, timedelta

class ZeroTrust:
    def __init__(self):
        self.users = {}
        self.sessions = {}
        self.access_policies = {}
        self.audit_log = []
        
    def register_user(self, username, password, role='user'):
        """Register a new user"""
        if username in self.users:
            return False, "User already exists"
        
        # Hash password
        salt = secrets.token_hex(16)
        password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
        
        self.users[username] = {
            'username': username,
            'password_hash': password_hash,
            'salt': salt,
            'role': role,
            'created_at': datetime.now().isoformat(),
            'last_login': None,
            'failed_attempts': 0,
            'locked': False
        }
        
        self._log_event('USER_REGISTERED', username, 'SUCCESS')
        return True, "User registered successfully"
    
    def authenticate(self, username, password, ip_address):
        """Authenticate user credentials"""
        if username not in self.users:
            self._log_event('AUTH_FAILED', username, 'USER_NOT_FOUND', ip_address)
            return False, None
        
        user = self.users[username]
        
        # Check if account is locked
        if user['locked']:
            self._log_event('AUTH_FAILED', username, 'ACCOUNT_LOCKED', ip_address)
            return False, None
        
        # Verify password
        password_hash = hashlib.sha256((password + user['salt']).encode()).hexdigest()
        
        if password_hash != user['password_hash']:
            user['failed_attempts'] += 1
            if user['failed_attempts'] >= 3:
                user['locked'] = True
                self._log_event('ACCOUNT_LOCKED', username, 'TOO_MANY_ATTEMPTS', ip_address)
            self._log_event('AUTH_FAILED', username, 'INVALID_PASSWORD', ip_address)
            return False, None
        
        # Reset failed attempts
        user['failed_attempts'] = 0
        user['last_login'] = datetime.now().isoformat()
        
        # Create session
        session_token = secrets.token_urlsafe(32)
        self.sessions[session_token] = {
            'username': username,
            'role': user['role'],
            'ip_address': ip_address,
            'created_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(hours=8)).isoformat(),
            'active': True
        }
        
        self._log_event('AUTH_SUCCESS', username, 'LOGIN', ip_address)
        return True, session_token
    
    def verify_session(self, session_token):
        """Verify session token"""
        if session_token not in self.sessions:
            return False, None
        
        session = self.sessions[session_token]
        
        # Check if session is active
        if not session['active']:
            return False, None
        
        # Check if session expired
        expires_at = datetime.fromisoformat(session['expires_at'])
        if datetime.now() > expires_at:
            session['active'] = False
            self._log_event('SESSION_EXPIRED', session['username'], 'TIMEOUT')
            return False, None
        
        return True, session
    
    def authorize(self, session_token, resource, action):
        """Authorize access to resource"""
        valid, session = self.verify_session(session_token)
        
        if not valid:
            self._log_event('ACCESS_DENIED', 'UNKNOWN', f'{action} {resource}', 'INVALID_SESSION')
            return False
        
        username = session['username']
        role = session['role']
        
        # Check access policy
        policy_key = f"{role}:{resource}:{action}"
        
        if policy_key in self.access_policies:
            allowed = self.access_policies[policy_key]
        else:
            # Default deny
            allowed = False
        
        if allowed:
            self._log_event('ACCESS_GRANTED', username, f'{action} {resource}')
        else:
            self._log_event('ACCESS_DENIED', username, f'{action} {resource}', 'INSUFFICIENT_PRIVILEGES')
        
        return allowed
    
    def set_access_policy(self, role, resource, action, allowed=True):
        """Set access policy for role"""
        policy_key = f"{role}:{resource}:{action}"
        self.access_policies[policy_key] = allowed
        print(f"[+] Policy set: {policy_key} = {allowed}")
    
    def revoke_session(self, session_token):
        """Revoke a session"""
        if session_token in self.sessions:
            session = self.sessions[session_token]
            session['active'] = False
            self._log_event('SESSION_REVOKED', session['username'], 'LOGOUT')
            return True
        return False
    
    def get_active_sessions(self):
        """Get all active sessions"""
        active = []
        for token, session in self.sessions.items():
            if session['active']:
                expires_at = datetime.fromisoformat(session['expires_at'])
                if datetime.now() <= expires_at:
                    active.append({
                        'username': session['username'],
                        'role': session['role'],
                        'ip_address': session['ip_address'],
                        'created_at': session['created_at']
                    })
        return active
    
    def _log_event(self, event_type, username, action, details=''):
        """Log security event"""
        event = {
            'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'username': username,
            'action': action,
            'details': details
        }
        self.audit_log.append(event)
    
    def get_audit_log(self, limit=100):
        """Get recent audit log entries"""
        return self.audit_log[-limit:]
    
    def save_state(self, filename='config/zero_trust_state.json'):
        """Save Zero Trust state"""
        state = {
            'users': self.users,
            'access_policies': self.access_policies,
            'audit_log': self.audit_log[-1000:]  # Keep last 1000 events
        }
        with open(filename, 'w') as f:
            json.dump(state, f, indent=2)
        print(f"[+] Zero Trust state saved to {filename}")
    
    def load_state(self, filename='config/zero_trust_state.json'):
        """Load Zero Trust state"""
        try:
            with open(filename, 'r') as f:
                state = json.load(f)
                self.users = state['users']
                self.access_policies = state['access_policies']
                self.audit_log = state['audit_log']
            print(f"[+] Zero Trust state loaded from {filename}")
        except FileNotFoundError:
            print(f"[!] No saved state found")

if __name__ == "__main__":
    print("="*60)
    print("Zero Trust Module - Identity & Access Control")
    print("="*60)
    
    # Initialize Zero Trust
    zt = ZeroTrust()
    
    # Register users
    print("\n[+] Registering users...")
    zt.register_user('admin', 'admin123', role='admin')
    zt.register_user('analyst', 'analyst123', role='analyst')
    zt.register_user('viewer', 'viewer123', role='viewer')
    
    # Set access policies
    print("\n[+] Setting access policies...")
    zt.set_access_policy('admin', 'firewall_rules', 'read', True)
    zt.set_access_policy('admin', 'firewall_rules', 'write', True)
    zt.set_access_policy('analyst', 'firewall_rules', 'read', True)
    zt.set_access_policy('analyst', 'firewall_rules', 'write', False)
    zt.set_access_policy('viewer', 'firewall_rules', 'read', True)
    zt.set_access_policy('viewer', 'firewall_rules', 'write', False)
    
    # Authenticate user
    print("\n[+] Authenticating admin...")
    success, token = zt.authenticate('admin', 'admin123', '192.168.1.10')
    
    if success:
        print(f"    Authentication successful! Token: {token[:20]}...")
        
        # Test authorization
        print("\n[+] Testing authorization...")
        can_read = zt.authorize(token, 'firewall_rules', 'read')
        can_write = zt.authorize(token, 'firewall_rules', 'write')
        print(f"    Can read firewall rules: {can_read}")
        print(f"    Can write firewall rules: {can_write}")
    
    # Get active sessions
    print("\n[+] Active sessions:")
    sessions = zt.get_active_sessions()
    for session in sessions:
        print(f"    {session['username']} ({session['role']}) from {session['ip_address']}")
    
    # Get audit log
    print("\n[+] Recent audit events:")
    for event in zt.get_audit_log(limit=5):
        print(f"    [{event['timestamp'][:19]}] {event['event_type']}: "
              f"{event['username']} - {event['action']}")
    
    # Save state
    zt.save_state()
    
    print("\n[✓] Zero Trust demonstration complete!")
