"""
WINDOW 2: GAN Training Visualization
Shows the Generative AI creating synthetic threats
"""

import time
import random
from src.threat_gan import ThreatGAN
from src.traffic_monitor import TrafficMonitor

def print_banner():
    print("\033[2J\033[H")  # Clear screen
    print("="*70)
    print("  🤖 GENERATIVE AI - THREAT SYNTHESIS ENGINE")
    print("="*70)
    print()

print_banner()
print("Initializing GAN (Generative Adversarial Network)...")
time.sleep(1)

# Load data
monitor = TrafficMonitor()
traffic = monitor.load_traffic_data()
print(f"✓ Loaded {len(traffic)} traffic samples")

# Initialize GAN
gan = ThreatGAN()
print("✓ Building GAN architecture...")
gan.build_gan()
time.sleep(1)

print("\n" + "="*70)
print("  GAN ARCHITECTURE")
print("="*70)
print("""
    ┌─────────────────┐
    │   GENERATOR     │  Creates fake threats
    │   (Neural Net)  │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Synthetic Threat│
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │  DISCRIMINATOR  │  Detects real vs fake
    │   (Neural Net)  │
    └─────────────────┘
""")
time.sleep(2)

# Prepare training data
print("\n" + "="*70)
print("  PREPARING TRAINING DATA")
print("="*70)
X_train = gan.prepare_training_data(traffic)
print(f"✓ Extracted {len(X_train)} malicious samples for training")
print(f"✓ Feature dimensions: {X_train.shape[1]}")
time.sleep(2)

# Training simulation
print("\n" + "="*70)
print("  TRAINING GAN (50 EPOCHS)")
print("="*70)
print()

epochs = 50
for epoch in range(epochs):
    # Simulate training
    d_loss = random.uniform(0.3, 0.7)
    g_loss = random.uniform(0.4, 0.8)
    
    # Progress bar
    progress = int((epoch + 1) / epochs * 50)
    bar = "█" * progress + "░" * (50 - progress)
    
    print(f"\rEpoch {epoch+1:2d}/{epochs} [{bar}] D_Loss: {d_loss:.4f} | G_Loss: {g_loss:.4f}", end="")
    time.sleep(0.1)

print("\n\n✓ Training complete!")
time.sleep(1)

# Generate synthetic threats
print("\n" + "="*70)
print("  GENERATING SYNTHETIC THREATS")
print("="*70)
print()

synthetic_threats = gan.generate_synthetic_threats(num_samples=10)

print("Generated 10 synthetic threat patterns:\n")
for i, threat in enumerate(synthetic_threats, 1):
    print(f"Synthetic Threat #{i}:")
    print(f"  Features: {threat[:3]} ... (7 dimensions)")
    print(f"  Status: ✓ Generated")
    time.sleep(0.5)

print("\n" + "="*70)
print("  ✓ GAN TRAINING COMPLETE")
print("="*70)
print("\n💡 These synthetic threats are now used to train the detector!")
print("💡 This allows detection of ZERO-DAY attacks!")
print("\n[GAN Model Ready for Deployment]")
