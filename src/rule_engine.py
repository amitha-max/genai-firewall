"""
Rule Engine - Dynamic Firewall Rule Creation
Automatically generates and manages firewall rules based on detected threats
"""

import json
from datetime import datetime, timedelta
from collections import defaultdict

class RuleEngine:
    def __init__(self):
        self.rules = []
        self.blocked_ips = set()
        self.rule_counter = 0
        self.rule_history = []
        
    def create_rule(self, threat, action='BLOCK', duration_hours=24):
        """Create a firewall rule based on detected threat"""
        self.rule_counter += 1
        
        rule = {
            'rule_id': f"RULE_{self.rule_counter:04d}",
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'src_ip': threat['src_ip'],
            'dst_ip': threat['dst_ip'],
            'dst_port': threat['dst_port'],
            'protocol': threat['protocol'],
            'threat_score': threat['threat_score'],
            'severity': threat['severity'],
            'expires_at': (datetime.now() + timedelta(hours=duration_hours)).isoformat(),
            'status': 'ACTIVE'
        }
        
        self.rules.append(rule)
        self.blocked_ips.add(threat['src_ip'])
        self.rule_history.append(rule)
        
        return rule
    
    def generate_rules_from_threats(self, threats):
        """Generate rules for all detected threats"""
        new_rules = []
        
        for threat in threats:
            # Determine action based on severity
            if threat['severity'] == 'HIGH':
                action = 'BLOCK'
                duration = 48  # 48 hours
            elif threat['severity'] == 'MEDIUM':
                action = 'BLOCK'
                duration = 24  # 24 hours
            else:
                action = 'LOG'
                duration = 12  # 12 hours
            
            rule = self.create_rule(threat, action=action, duration_hours=duration)
            new_rules.append(rule)
        
        print(f"[+] Generated {len(new_rules)} new firewall rules")
        return new_rules
    
    def check_rule_expiry(self):
        """Remove expired rules"""
        current_time = datetime.now()
        expired_count = 0
        
        for rule in self.rules:
            expires_at = datetime.fromisoformat(rule['expires_at'])
            if current_time > expires_at:
                rule['status'] = 'EXPIRED'
                self.blocked_ips.discard(rule['src_ip'])
                expired_count += 1
        
        # Remove expired rules
        self.rules = [r for r in self.rules if r['status'] == 'ACTIVE']
        
        if expired_count > 0:
            print(f"[+] Removed {expired_count} expired rules")
        
        return expired_count
    
    def optimize_rules(self):
        """Optimize rule set by removing duplicates and conflicts"""
        # Group rules by source IP
        ip_rules = defaultdict(list)
        for rule in self.rules:
            ip_rules[rule['src_ip']].append(rule)
        
        optimized_rules = []
        removed_count = 0
        
        for src_ip, rules in ip_rules.items():
            if len(rules) > 1:
                # Keep only the most restrictive rule
                most_restrictive = max(rules, key=lambda r: r['threat_score'])
                optimized_rules.append(most_restrictive)
                removed_count += len(rules) - 1
            else:
                optimized_rules.append(rules[0])
        
        self.rules = optimized_rules
        
        if removed_count > 0:
            print(f"[+] Optimized rules: removed {removed_count} redundant rules")
        
        return removed_count
    
    def is_blocked(self, src_ip):
        """Check if an IP is currently blocked"""
        return src_ip in self.blocked_ips
    
    def get_active_rules(self):
        """Get all active rules"""
        self.check_rule_expiry()
        return [r for r in self.rules if r['status'] == 'ACTIVE']
    
    def get_rule_statistics(self):
        """Get rule statistics"""
        active_rules = self.get_active_rules()
        
        stats = {
            'total_rules': len(active_rules),
            'blocked_ips': len(self.blocked_ips),
            'rules_by_severity': defaultdict(int),
            'rules_by_action': defaultdict(int),
            'total_rules_created': self.rule_counter
        }
        
        for rule in active_rules:
            stats['rules_by_severity'][rule['severity']] += 1
            stats['rules_by_action'][rule['action']] += 1
        
        return stats
    
    def export_rules(self, format='iptables'):
        """Export rules in firewall format"""
        if format == 'iptables':
            return self._export_iptables()
        elif format == 'json':
            return self._export_json()
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def _export_iptables(self):
        """Export rules as iptables commands"""
        commands = ["#!/bin/bash", "# Auto-generated firewall rules", ""]
        
        for rule in self.get_active_rules():
            if rule['action'] == 'BLOCK':
                cmd = f"iptables -A INPUT -s {rule['src_ip']} -p {rule['protocol'].lower()} "
                cmd += f"--dport {rule['dst_port']} -j DROP  # {rule['severity']} threat"
                commands.append(cmd)
        
        return "\n".join(commands)
    
    def _export_json(self):
        """Export rules as JSON"""
        return json.dumps(self.get_active_rules(), indent=2)
    
    def save_rules(self, filename='config/firewall_rules.json'):
        """Save rules to file"""
        with open(filename, 'w') as f:
            json.dump({
                'rules': self.rules,
                'blocked_ips': list(self.blocked_ips),
                'rule_counter': self.rule_counter
            }, f, indent=2)
        print(f"[+] Rules saved to {filename}")
    
    def load_rules(self, filename='config/firewall_rules.json'):
        """Load rules from file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.rules = data['rules']
                self.blocked_ips = set(data['blocked_ips'])
                self.rule_counter = data['rule_counter']
            print(f"[+] Rules loaded from {filename}")
        except FileNotFoundError:
            print(f"[!] No saved rules found")

if __name__ == "__main__":
    print("="*60)
    print("Rule Engine - Dynamic Firewall Rule Creation")
    print("="*60)
    
    # Initialize rule engine
    engine = RuleEngine()
    
    # Sample threats
    sample_threats = [
        {
            'src_ip': '192.168.1.100',
            'dst_ip': '10.0.0.50',
            'dst_port': 22,
            'protocol': 'TCP',
            'threat_score': 95.5,
            'severity': 'HIGH'
        },
        {
            'src_ip': '192.168.1.101',
            'dst_ip': '10.0.0.50',
            'dst_port': 80,
            'protocol': 'TCP',
            'threat_score': 72.3,
            'severity': 'MEDIUM'
        },
        {
            'src_ip': '192.168.1.102',
            'dst_ip': '10.0.0.100',
            'dst_port': 443,
            'protocol': 'TCP',
            'threat_score': 55.1,
            'severity': 'LOW'
        }
    ]
    
    # Generate rules
    rules = engine.generate_rules_from_threats(sample_threats)
    
    print(f"\n[+] Created Rules:")
    for rule in rules:
        print(f"    {rule['rule_id']}: {rule['action']} {rule['src_ip']} "
              f"[{rule['severity']}] expires in {rule['expires_at'][:10]}")
    
    # Get statistics
    stats = engine.get_rule_statistics()
    print(f"\n[+] Rule Statistics:")
    print(f"    Active Rules: {stats['total_rules']}")
    print(f"    Blocked IPs: {stats['blocked_ips']}")
    print(f"    By Severity: {dict(stats['rules_by_severity'])}")
    
    # Export rules
    print(f"\n[+] Exported iptables rules:")
    print(engine.export_rules('iptables'))
    
    # Save rules
    engine.save_rules()
    
    print("\n[✓] Rule engine demonstration complete!")
