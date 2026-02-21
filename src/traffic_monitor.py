"""
Traffic Monitor - Network Packet Capture & Analysis
Captures and analyzes network traffic for threat detection
"""

import json
import time
from datetime import datetime
from collections import defaultdict
import random

class TrafficMonitor:
    def __init__(self, interface="eth0"):
        self.interface = interface
        self.traffic_log = []
        self.stats = defaultdict(int)
        
    def extract_features(self, packet_data):
        """Extract features from network packet"""
        features = {
            'timestamp': datetime.now().isoformat(),
            'src_ip': packet_data.get('src_ip'),
            'dst_ip': packet_data.get('dst_ip'),
            'src_port': packet_data.get('src_port'),
            'dst_port': packet_data.get('dst_port'),
            'protocol': packet_data.get('protocol'),
            'packet_size': packet_data.get('size'),
            'flags': packet_data.get('flags', ''),
        }
        return features
    
    def generate_demo_traffic(self):
        """Generate demo traffic for testing"""
        protocols = ['TCP', 'UDP', 'ICMP', 'HTTP', 'HTTPS']
        normal_ports = [80, 443, 22, 21, 25, 53]
        suspicious_ports = [1337, 4444, 6667, 31337]
        
        traffic = []
        
        # Generate normal traffic (80%)
        for _ in range(800):
            packet = {
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.choice(normal_ports),
                'protocol': random.choice(protocols[:3]),
                'size': random.randint(64, 1500),
                'flags': 'SYN-ACK',
                'label': 'normal'
            }
            traffic.append(packet)
        
        # Generate suspicious traffic (20%)
        for _ in range(200):
            attack_type = random.choice(['port_scan', 'ddos', 'sql_injection'])
            
            if attack_type == 'port_scan':
                packet = {
                    'src_ip': f"192.168.1.{random.randint(1, 10)}",
                    'dst_ip': "10.0.0.100",
                    'src_port': random.randint(1024, 65535),
                    'dst_port': random.randint(1, 65535),
                    'protocol': 'TCP',
                    'size': 64,
                    'flags': 'SYN',
                    'label': 'malicious'
                }
            elif attack_type == 'ddos':
                packet = {
                    'src_ip': f"192.168.{random.randint(1, 254)}.{random.randint(1, 254)}",
                    'dst_ip': "10.0.0.50",
                    'src_port': random.randint(1024, 65535),
                    'dst_port': 80,
                    'protocol': 'TCP',
                    'size': random.randint(1400, 1500),
                    'flags': 'SYN',
                    'label': 'malicious'
                }
            else:  # sql_injection
                packet = {
                    'src_ip': f"192.168.1.{random.randint(1, 254)}",
                    'dst_ip': "10.0.0.200",
                    'src_port': random.randint(1024, 65535),
                    'dst_port': 3306,
                    'protocol': 'TCP',
                    'size': random.randint(200, 800),
                    'flags': 'PSH-ACK',
                    'label': 'malicious'
                }
            
            traffic.append(packet)
        
        random.shuffle(traffic)
        return traffic
    
    def save_traffic_data(self, filename='data/traffic_data.json'):
        """Save captured traffic to file"""
        traffic = self.generate_demo_traffic()
        
        with open(filename, 'w') as f:
            json.dump(traffic, f, indent=2)
        
        print(f"[+] Generated {len(traffic)} traffic samples")
        print(f"[+] Saved to {filename}")
        return traffic
    
    def load_traffic_data(self, filename='data/traffic_data.json'):
        """Load traffic data from file"""
        try:
            with open(filename, 'r') as f:
                traffic = json.load(f)
            print(f"[+] Loaded {len(traffic)} traffic samples")
            return traffic
        except FileNotFoundError:
            print(f"[!] File not found. Generating new data...")
            return self.save_traffic_data(filename)
    
    def get_statistics(self, traffic):
        """Calculate traffic statistics"""
        stats = {
            'total_packets': len(traffic),
            'protocols': defaultdict(int),
            'top_src_ips': defaultdict(int),
            'top_dst_ports': defaultdict(int),
            'malicious_count': 0,
            'normal_count': 0
        }
        
        for packet in traffic:
            stats['protocols'][packet['protocol']] += 1
            stats['top_src_ips'][packet['src_ip']] += 1
            stats['top_dst_ports'][packet['dst_port']] += 1
            
            if packet.get('label') == 'malicious':
                stats['malicious_count'] += 1
            else:
                stats['normal_count'] += 1
        
        # Get top 5
        stats['top_src_ips'] = dict(sorted(stats['top_src_ips'].items(), 
                                           key=lambda x: x[1], reverse=True)[:5])
        stats['top_dst_ports'] = dict(sorted(stats['top_dst_ports'].items(), 
                                             key=lambda x: x[1], reverse=True)[:5])
        
        return stats

if __name__ == "__main__":
    print("="*60)
    print("Traffic Monitor - Network Analysis Module")
    print("="*60)
    
    monitor = TrafficMonitor()
    
    # Generate and save traffic data
    traffic = monitor.save_traffic_data()
    
    # Display statistics
    stats = monitor.get_statistics(traffic)
    print(f"\n[+] Traffic Statistics:")
    print(f"    Total Packets: {stats['total_packets']}")
    print(f"    Normal: {stats['normal_count']} ({stats['normal_count']/stats['total_packets']*100:.1f}%)")
    print(f"    Malicious: {stats['malicious_count']} ({stats['malicious_count']/stats['total_packets']*100:.1f}%)")
    print(f"\n[+] Protocol Distribution:")
    for proto, count in stats['protocols'].items():
        print(f"    {proto}: {count}")
    print(f"\n[+] Top Source IPs:")
    for ip, count in stats['top_src_ips'].items():
        print(f"    {ip}: {count} packets")
    
    print("\n[✓] Traffic monitoring complete!")
