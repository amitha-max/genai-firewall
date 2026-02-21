"""
Main Execution Script - GenAI SecureShield
Runs all components in sequence for demo
"""

import os
import sys

def print_banner():
    print("="*70)
    print(" " * 15 + "GenAI SecureShield")
    print(" " * 10 + "Next-Generation Firewall with Zero Trust")
    print(" " * 15 + "Problem Statement 17 Solution")
    print("="*70)
    print()

def run_component(name, script):
    print(f"\n{'='*70}")
    print(f"Running: {name}")
    print(f"{'='*70}\n")
    
    try:
        exec(open(script).read())
        print(f"\n[✓] {name} completed successfully!")
        return True
    except Exception as e:
        print(f"\n[✗] Error in {name}: {str(e)}")
        return False

def main():
    print_banner()
    
    print("This script will run all components in sequence:")
    print("1. Traffic Monitor - Generate demo data")
    print("2. Threat GAN - Train generative model")
    print("3. Anomaly Detector - Train ML model")
    print("4. Rule Engine - Generate firewall rules")
    print("5. Zero Trust - Setup access control")
    print()
    
    response = input("Continue? (y/n): ")
    if response.lower() != 'y':
        print("Aborted.")
        return
    
    # Change to src directory
    os.chdir('src')
    
    # Run components
    components = [
        ("Traffic Monitor", "traffic_monitor.py"),
        ("Threat GAN", "threat_gan.py"),
        ("Anomaly Detector", "anomaly_detector.py"),
        ("Rule Engine", "rule_engine.py"),
        ("Zero Trust", "zero_trust.py")
    ]
    
    results = []
    for name, script in components:
        success = run_component(name, script)
        results.append((name, success))
    
    # Summary
    print("\n" + "="*70)
    print("EXECUTION SUMMARY")
    print("="*70)
    
    for name, success in results:
        status = "✓ SUCCESS" if success else "✗ FAILED"
        print(f"{name:.<50} {status}")
    
    print("\n" + "="*70)
    print("All components executed!")
    print("\nTo start the dashboard, run:")
    print("  python src/dashboard_app.py")
    print("\nThen open: http://localhost:5000")
    print("="*70)

if __name__ == "__main__":
    main()
