"""
Test Script - Verify All Components
Quick verification that all modules work correctly
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("\n[TEST 1] Checking package imports...")
    
    packages = [
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('sklearn', 'Scikit-learn'),
        ('tensorflow', 'TensorFlow'),
        ('flask', 'Flask'),
        ('joblib', 'Joblib')
    ]
    
    failed = []
    for package, name in packages:
        try:
            __import__(package)
            print(f"  ✓ {name}")
        except ImportError:
            print(f"  ✗ {name} - NOT INSTALLED")
            failed.append(name)
    
    if failed:
        print(f"\n[FAILED] Missing packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("[PASSED] All packages installed")
    return True

def test_file_structure():
    """Test if all required files exist"""
    print("\n[TEST 2] Checking file structure...")
    
    required_files = [
        'src/traffic_monitor.py',
        'src/threat_gan.py',
        'src/anomaly_detector.py',
        'src/rule_engine.py',
        'src/zero_trust.py',
        'src/dashboard_app.py',
        'dashboard/index.html',
        'requirements.txt',
        'README.md'
    ]
    
    missing = []
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - MISSING")
            missing.append(file)
    
    if missing:
        print(f"\n[FAILED] Missing files: {', '.join(missing)}")
        return False
    
    print("[PASSED] All files present")
    return True

def test_traffic_monitor():
    """Test traffic monitor module"""
    print("\n[TEST 3] Testing Traffic Monitor...")
    
    try:
        sys.path.insert(0, 'src')
        from traffic_monitor import TrafficMonitor
        
        monitor = TrafficMonitor()
        traffic = monitor.generate_demo_traffic()
        
        assert len(traffic) == 1000, "Should generate 1000 packets"
        assert 'src_ip' in traffic[0], "Packets should have src_ip"
        
        print("  ✓ Traffic generation works")
        print(f"  ✓ Generated {len(traffic)} packets")
        print("[PASSED] Traffic Monitor")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        print("[FAILED] Traffic Monitor")
        return False

def test_anomaly_detector():
    """Test anomaly detector module"""
    print("\n[TEST 4] Testing Anomaly Detector...")
    
    try:
        from anomaly_detector import AnomalyDetector
        from traffic_monitor import TrafficMonitor
        
        monitor = TrafficMonitor()
        traffic = monitor.generate_demo_traffic()
        
        detector = AnomalyDetector()
        X, y = detector.extract_features(traffic)
        
        assert X.shape[0] == len(traffic), "Feature count should match traffic"
        assert X.shape[1] == 7, "Should have 7 features"
        
        print("  ✓ Feature extraction works")
        print(f"  ✓ Extracted {X.shape[0]} samples with {X.shape[1]} features")
        print("[PASSED] Anomaly Detector")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        print("[FAILED] Anomaly Detector")
        return False

def test_rule_engine():
    """Test rule engine module"""
    print("\n[TEST 5] Testing Rule Engine...")
    
    try:
        from rule_engine import RuleEngine
        
        engine = RuleEngine()
        
        # Test rule creation
        threat = {
            'src_ip': '192.168.1.100',
            'dst_ip': '10.0.0.50',
            'dst_port': 22,
            'protocol': 'TCP',
            'threat_score': 95.5,
            'severity': 'HIGH'
        }
        
        rule = engine.create_rule(threat)
        
        assert rule['rule_id'] is not None, "Rule should have ID"
        assert rule['action'] == 'BLOCK', "High severity should block"
        
        print("  ✓ Rule creation works")
        print(f"  ✓ Created rule: {rule['rule_id']}")
        print("[PASSED] Rule Engine")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        print("[FAILED] Rule Engine")
        return False

def test_zero_trust():
    """Test zero trust module"""
    print("\n[TEST 6] Testing Zero Trust...")
    
    try:
        from zero_trust import ZeroTrust
        
        zt = ZeroTrust()
        
        # Test user registration
        success, msg = zt.register_user('testuser', 'testpass', 'user')
        assert success, "User registration should succeed"
        
        # Test authentication
        success, token = zt.authenticate('testuser', 'testpass', '127.0.0.1')
        assert success, "Authentication should succeed"
        assert token is not None, "Should return token"
        
        print("  ✓ User registration works")
        print("  ✓ Authentication works")
        print("  ✓ Session management works")
        print("[PASSED] Zero Trust")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        print("[FAILED] Zero Trust")
        return False

def test_threat_gan():
    """Test GAN module (basic structure only)"""
    print("\n[TEST 7] Testing Threat GAN...")
    
    try:
        from threat_gan import ThreatGAN
        
        gan = ThreatGAN()
        gan.build_gan()
        
        assert gan.generator is not None, "Generator should be built"
        assert gan.discriminator is not None, "Discriminator should be built"
        
        print("  ✓ GAN architecture builds successfully")
        print("  ✓ Generator created")
        print("  ✓ Discriminator created")
        print("[PASSED] Threat GAN")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        print("[FAILED] Threat GAN")
        return False

def main():
    print("="*70)
    print(" " * 20 + "GenAI SecureShield")
    print(" " * 20 + "Component Test Suite")
    print("="*70)
    
    tests = [
        test_imports,
        test_file_structure,
        test_traffic_monitor,
        test_anomaly_detector,
        test_rule_engine,
        test_zero_trust,
        test_threat_gan
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n[ERROR] Test crashed: {str(e)}")
            results.append(False)
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\nPassed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED! System is ready for demo.")
    else:
        print("\n✗ SOME TESTS FAILED. Please fix issues before demo.")
    
    print("="*70)

if __name__ == "__main__":
    main()
