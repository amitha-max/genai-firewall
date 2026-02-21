"""
Threat GAN - Generative Adversarial Network for Synthetic Threat Generation
Generates synthetic attack patterns to improve threat detection
"""

import numpy as np
import json
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import joblib

class ThreatGAN:
    def __init__(self, latent_dim=100, feature_dim=7):
        self.latent_dim = latent_dim
        self.feature_dim = feature_dim
        self.generator = None
        self.discriminator = None
        self.gan = None
        
    def build_generator(self):
        """Build generator network"""
        model = keras.Sequential([
            layers.Dense(128, activation='relu', input_dim=self.latent_dim),
            layers.BatchNormalization(),
            layers.Dense(256, activation='relu'),
            layers.BatchNormalization(),
            layers.Dense(512, activation='relu'),
            layers.BatchNormalization(),
            layers.Dense(self.feature_dim, activation='tanh')
        ], name='generator')
        return model
    
    def build_discriminator(self):
        """Build discriminator network"""
        model = keras.Sequential([
            layers.Dense(512, activation='relu', input_dim=self.feature_dim),
            layers.Dropout(0.3),
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(1, activation='sigmoid')
        ], name='discriminator')
        return model
    
    def build_gan(self):
        """Build complete GAN"""
        self.generator = self.build_generator()
        self.discriminator = self.build_discriminator()
        
        # Compile discriminator
        self.discriminator.compile(
            optimizer=keras.optimizers.Adam(0.0002, 0.5),
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        # Build GAN
        self.discriminator.trainable = False
        gan_input = layers.Input(shape=(self.latent_dim,))
        generated_data = self.generator(gan_input)
        gan_output = self.discriminator(generated_data)
        
        self.gan = keras.Model(gan_input, gan_output, name='gan')
        self.gan.compile(
            optimizer=keras.optimizers.Adam(0.0002, 0.5),
            loss='binary_crossentropy'
        )
        
        print("[+] GAN architecture built successfully")
    
    def prepare_training_data(self, traffic_data):
        """Prepare traffic data for GAN training"""
        malicious_samples = [p for p in traffic_data if p.get('label') == 'malicious']
        
        features = []
        for packet in malicious_samples:
            # Normalize features to [-1, 1]
            feature_vector = [
                (int(packet['src_ip'].split('.')[-1]) - 127) / 127,
                (int(packet['dst_ip'].split('.')[-1]) - 127) / 127,
                (packet['src_port'] - 32768) / 32768,
                (packet['dst_port'] - 32768) / 32768,
                (packet['size'] - 750) / 750,
                1 if packet['protocol'] == 'TCP' else -1,
                1 if 'SYN' in packet['flags'] else -1
            ]
            features.append(feature_vector)
        
        return np.array(features)
    
    def train(self, X_train, epochs=100, batch_size=32):
        """Train the GAN"""
        print(f"[+] Training GAN on {len(X_train)} malicious samples...")
        
        for epoch in range(epochs):
            # Train Discriminator
            idx = np.random.randint(0, X_train.shape[0], batch_size)
            real_data = X_train[idx]
            
            noise = np.random.normal(0, 1, (batch_size, self.latent_dim))
            fake_data = self.generator.predict(noise, verbose=0)
            
            d_loss_real = self.discriminator.train_on_batch(real_data, np.ones((batch_size, 1)))
            d_loss_fake = self.discriminator.train_on_batch(fake_data, np.zeros((batch_size, 1)))
            d_loss = 0.5 * np.add(d_loss_real, d_loss_fake)
            
            # Train Generator
            noise = np.random.normal(0, 1, (batch_size, self.latent_dim))
            g_loss = self.gan.train_on_batch(noise, np.ones((batch_size, 1)))
            
            if epoch % 10 == 0:
                print(f"Epoch {epoch}/{epochs} - D Loss: {d_loss[0]:.4f}, G Loss: {g_loss:.4f}")
        
        print("[✓] GAN training complete!")
    
    def generate_synthetic_threats(self, num_samples=100):
        """Generate synthetic threat patterns"""
        noise = np.random.normal(0, 1, (num_samples, self.latent_dim))
        synthetic_data = self.generator.predict(noise, verbose=0)
        
        print(f"[+] Generated {num_samples} synthetic threat patterns")
        return synthetic_data
    
    def save_model(self, path='models/threat_gan.h5'):
        """Save trained GAN model"""
        self.generator.save(path)
        print(f"[+] Model saved to {path}")
    
    def load_model(self, path='models/threat_gan.h5'):
        """Load trained GAN model"""
        self.generator = keras.models.load_model(path)
        print(f"[+] Model loaded from {path}")

if __name__ == "__main__":
    print("="*60)
    print("Threat GAN - Synthetic Attack Pattern Generator")
    print("="*60)
    
    # Load traffic data
    with open('data/traffic_data.json', 'r') as f:
        traffic_data = json.load(f)
    
    # Initialize and build GAN
    gan = ThreatGAN()
    gan.build_gan()
    
    # Prepare training data
    X_train = gan.prepare_training_data(traffic_data)
    print(f"[+] Training data shape: {X_train.shape}")
    
    # Train GAN
    gan.train(X_train, epochs=50, batch_size=32)
    
    # Generate synthetic threats
    synthetic_threats = gan.generate_synthetic_threats(num_samples=50)
    print(f"[+] Synthetic threats shape: {synthetic_threats.shape}")
    print(f"[+] Sample synthetic threat:\n{synthetic_threats[0]}")
    
    # Save model
    gan.save_model()
    
    print("\n[✓] Threat GAN training complete!")
