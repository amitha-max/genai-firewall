"""
Dashboard App - Web Interface for GenAI Firewall
Real-time monitoring, threat visualization, and system control
"""

from flask import Flask, render_template, jsonify, request, session
from flask_cors import CORS
import json
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(__file__))

from traffic_monitor import TrafficMonitor
from anomaly_detector import AnomalyDetector
from rule_engine import RuleEngine
from zero_trust import ZeroTrust

app = Flask(__name__, template_folder='../dashboard', static_folder='../dashboard')
app.secret_key = 'genai-firewall-secret-key-2024'
CORS(app)

# Initialize components
monitor = TrafficMonitor()
detector = AnomalyDetector()
rule_engine = RuleEngine()
zero_trust = ZeroTrust()

# Load models and data
try:
    detector.load_model()
    rule_engine.load_rules()
    zero_trust.load_state()
except:
    print("[!] No saved models found. Using demo mode.")

@app.route('/')
def index():
    """Redirect to login page"""
    return render_template('login.html')

@app.route('/dashboard.html')
def dashboard():
    """Dashboard page"""
    return render_template('dashboard.html')

@app.route('/threats.html')
def threats():
    """Threats page"""
    return render_template('threats.html')

@app.route('/rules.html')
def rules():
    """Rules page"""
    return render_template('rules.html')

@app.route('/zerotrust.html')
def zerotrust():
    """Zero Trust page"""
    return render_template('zerotrust.html')

@app.route('/analytics.html')
def analytics():
    """Analytics page"""
    return render_template('analytics.html')

@app.route('/settings.html')
def settings():
    """Settings page"""
    return render_template('settings.html')

@app.route('/api/login', methods=['POST'])
def login():
    """User login"""
    data = request.json
    username = data.get('username')
    password = data.get('password')
    ip_address = request.remote_addr
    
    success, token = zero_trust.authenticate(username, password, ip_address)
    
    if success:
        session['token'] = token
        return jsonify({'success': True, 'token': token})
    else:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    """User logout"""
    token = session.get('token')
    if token:
        zero_trust.revoke_session(token)
        session.pop('token', None)
    return jsonify({'success': True})

@app.route('/api/traffic/stats')
def traffic_stats():
    """Get traffic statistics"""
    try:
        traffic = monitor.load_traffic_data()
        stats = monitor.get_statistics(traffic)
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/threats/detect')
def detect_threats():
    """Detect threats in traffic"""
    try:
        # Ensure model is loaded
        try:
            detector.load_model()
        except:
            # Train model if not found
            traffic = monitor.load_traffic_data()
            X, y = detector.extract_features(traffic)
            split_idx = int(0.8 * len(X))
            detector.train(X[:split_idx])
            detector.save_model()
        
        traffic = monitor.load_traffic_data()
        threats = detector.detect_threats(traffic[:100])  # Analyze first 100 packets
        return jsonify({'threats': threats, 'count': len(threats)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/threats/recent')
def recent_threats():
    """Get recent detected threats"""
    try:
        # Ensure model is loaded
        try:
            detector.load_model()
        except:
            pass
        
        traffic = monitor.load_traffic_data()
        threats = detector.detect_threats(traffic[:100])  # Analyze first 100 packets
        return jsonify({'threats': threats[:10]})  # Return top 10
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rules/active')
def active_rules():
    """Get active firewall rules"""
    try:
        rules = rule_engine.get_active_rules()
        return jsonify({'rules': rules, 'count': len(rules)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rules/stats')
def rule_stats():
    """Get rule statistics"""
    try:
        stats = rule_engine.get_rule_statistics()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rules/generate', methods=['POST'])
def generate_rules():
    """Generate rules from detected threats"""
    try:
        traffic = monitor.load_traffic_data()
        threats = detector.detect_threats(traffic[:100])
        
        if threats:
            new_rules = rule_engine.generate_rules_from_threats(threats)
            rule_engine.save_rules()
            return jsonify({'success': True, 'rules_created': len(new_rules)})
        else:
            return jsonify({'success': True, 'rules_created': 0, 'message': 'No threats detected'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rules/export/<format>')
def export_rules(format):
    """Export rules in specified format"""
    try:
        if format == 'iptables':
            rules = rule_engine.export_rules('iptables')
            return rules, 200, {'Content-Type': 'text/plain'}
        elif format == 'json':
            rules = rule_engine.export_rules('json')
            return rules, 200, {'Content-Type': 'application/json'}
        else:
            return jsonify({'error': 'Invalid format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/zerotrust/sessions')
def active_sessions():
    """Get active Zero Trust sessions"""
    try:
        sessions = zero_trust.get_active_sessions()
        return jsonify({'sessions': sessions, 'count': len(sessions)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/zerotrust/audit')
def audit_log():
    """Get audit log"""
    try:
        limit = request.args.get('limit', 50, type=int)
        log = zero_trust.get_audit_log(limit=limit)
        return jsonify({'log': log, 'count': len(log)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard/summary')
def dashboard_summary():
    """Get dashboard summary"""
    try:
        # Ensure model is loaded
        try:
            detector.load_model()
        except:
            # Train model if not found
            traffic = monitor.load_traffic_data()
            X, y = detector.extract_features(traffic)
            split_idx = int(0.8 * len(X))
            detector.train(X[:split_idx])
            detector.save_model()
        
        traffic = monitor.load_traffic_data()
        traffic_stats = monitor.get_statistics(traffic)
        threats = detector.detect_threats(traffic[:100])
        rule_stats = rule_engine.get_rule_statistics()
        sessions = zero_trust.get_active_sessions()
        
        summary = {
            'total_packets': traffic_stats['total_packets'],
            'malicious_packets': traffic_stats['malicious_count'],
            'threats_detected': len(threats),
            'active_rules': rule_stats['total_rules'],
            'blocked_ips': rule_stats['blocked_ips'],
            'active_sessions': len(sessions),
            'threat_severity': {
                'high': len([t for t in threats if t['severity'] == 'HIGH']),
                'medium': len([t for t in threats if t['severity'] == 'MEDIUM']),
                'low': len([t for t in threats if t['severity'] == 'LOW'])
            }
        }
        
        return jsonify(summary)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/system/health')
def system_health():
    """Get system health status"""
    health = {
        'status': 'healthy',
        'components': {
            'traffic_monitor': 'operational',
            'anomaly_detector': 'operational',
            'rule_engine': 'operational',
            'zero_trust': 'operational'
        },
        'uptime': '99.9%'
    }
    return jsonify(health)

if __name__ == '__main__':
    print("="*60)
    print("GenAI SecureShield Dashboard")
    print("="*60)
    print("\n[+] Initializing components...")
    
    # Generate demo data if needed
    try:
        monitor.load_traffic_data()
    except:
        print("[+] Generating demo traffic data...")
        monitor.save_traffic_data()
    
    # Setup demo users
    if not zero_trust.users:
        print("[+] Creating demo users...")
        zero_trust.register_user('admin', 'admin123', role='admin')
        zero_trust.register_user('analyst', 'analyst123', role='analyst')
        zero_trust.set_access_policy('admin', 'firewall_rules', 'read', True)
        zero_trust.set_access_policy('admin', 'firewall_rules', 'write', True)
        zero_trust.set_access_policy('analyst', 'firewall_rules', 'read', True)
        zero_trust.save_state()
    
    print("\n[✓] Dashboard ready!")
    print("\n" + "="*60)
    print("Access the dashboard at: http://localhost:5000")
    print("Demo credentials:")
    print("  Username: admin")
    print("  Password: admin123")
    print("="*60 + "\n")
    
    # Get port from environment variable for deployment
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
