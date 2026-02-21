"""
Anomaly Detector - ML-based Network Threat Detection
Uses Isolation Forest to detect anomalous network behavior
"""

import numpy as np
import json
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix
import joblib

class AnomalyDetector:
    def __init__(self, contamination=0.2):
        self.model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        self.feature_names = ['src_ip', 'dst_ip', 'src_port', 'dst_port', 
                              'size', 'protocol', 'flags']
        
    def extract_features(self, traffic_data):
        """Extract numerical features from traffic data"""
        features = []
        labels = []
        
        for packet in traffic_data:
            feature_vector = [
                int(packet['src_ip'].split('.')[-1]),
                int(packet['dst_ip'].split('.')[-1]),
                packet['src_port'],
                packet['dst_port'],
                packet['size'],
                1 if packet['protocol'] == 'TCP' else 0,
                1 if 'SYN' in packet['flags'] else 0
            ]
            features.append(feature_vector)
            labels.append(1 if packet.get('label') == 'malicious' else 0)
        
        return np.array(features), np.array(labels)
    
    def train(self, X_train):
        """Train the anomaly detection model"""
        print(f"[+] Training Isolation Forest on {len(X_train)} samples...")
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X_train)
        
        # Train model
        self.model.fit(X_scaled)
        
        print("[✓] Training complete!")
    
    def predict(self, X_test):
        """Predict anomalies in test data"""
        X_scaled = self.scaler.transform(X_test)
        predictions = self.model.predict(X_scaled)
        
        # Convert: -1 (anomaly) -> 1 (malicious), 1 (normal) -> 0
        predictions = np.where(predictions == -1, 1, 0)
        
        return predictions
    
    def get_threat_score(self, X_test):
        """Get anomaly scores (0-100, higher = more suspicious)"""
        X_scaled = self.scaler.transform(X_test)
        scores = self.model.score_samples(X_scaled)
        
        # Normalize to 0-100 scale
        min_score = scores.min()
        max_score = scores.max()
        normalized_scores = 100 * (1 - (scores - min_score) / (max_score - min_score))
        
        return normalized_scores
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        predictions = self.predict(X_test)
        
        print("\n[+] Model Evaluation:")
        print("\nClassification Report:")
        print(classification_report(y_test, predictions, 
                                   target_names=['Normal', 'Malicious']))
        
        print("\nConfusion Matrix:")
        cm = confusion_matrix(y_test, predictions)
        print(f"True Negatives: {cm[0][0]}, False Positives: {cm[0][1]}")
        print(f"False Negatives: {cm[1][0]}, True Positives: {cm[1][1]}")
        
        accuracy = (cm[0][0] + cm[1][1]) / cm.sum()
        print(f"\nAccuracy: {accuracy*100:.2f}%")
        
        return accuracy
    
    def detect_threats(self, traffic_data):
        """Detect threats in real-time traffic"""
        X, _ = self.extract_features(traffic_data)
        predictions = self.predict(X)
        threat_scores = self.get_threat_score(X)
        
        threats = []
        for i, (packet, pred, score) in enumerate(zip(traffic_data, predictions, threat_scores)):
            if pred == 1:  # Malicious
                threat = {
                    'id': i,
                    'src_ip': packet['src_ip'],
                    'dst_ip': packet['dst_ip'],
                    'dst_port': packet['dst_port'],
                    'protocol': packet['protocol'],
                    'threat_score': float(score),
                    'severity': 'HIGH' if score > 80 else 'MEDIUM' if score > 60 else 'LOW'
                }
                threats.append(threat)
        
        return threats
    
    def save_model(self, model_path='models/anomaly_detector.pkl', 
                   scaler_path='models/scaler.pkl'):
        """Save trained model and scaler"""
        joblib.dump(self.model, model_path)
        joblib.dump(self.scaler, scaler_path)
        print(f"[+] Model saved to {model_path}")
    
    def load_model(self, model_path='models/anomaly_detector.pkl', 
                   scaler_path='models/scaler.pkl'):
        """Load trained model and scaler"""
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        print(f"[+] Model loaded from {model_path}")

if __name__ == "__main__":
    print("="*60)
    print("Anomaly Detector - ML-based Threat Detection")
    print("="*60)
    
    # Load traffic data
    with open('data/traffic_data.json', 'r') as f:
        traffic_data = json.load(f)
    
    # Initialize detector
    detector = AnomalyDetector(contamination=0.2)
    
    # Extract features
    X, y = detector.extract_features(traffic_data)
    print(f"[+] Extracted features shape: {X.shape}")
    print(f"[+] Malicious samples: {y.sum()} ({y.sum()/len(y)*100:.1f}%)")
    
    # Split data (80% train, 20% test)
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    # Train model
    detector.train(X_train)
    
    # Evaluate model
    accuracy = detector.evaluate(X_test, y_test)
    
    # Detect threats
    test_traffic = traffic_data[split_idx:split_idx+50]
    threats = detector.detect_threats(test_traffic)
    
    print(f"\n[+] Detected {len(threats)} threats in test traffic:")
    for threat in threats[:5]:  # Show first 5
        print(f"    {threat['src_ip']} -> {threat['dst_ip']}:{threat['dst_port']} "
              f"[Score: {threat['threat_score']:.1f}, Severity: {threat['severity']}]")
    
    # Save model
    detector.save_model()
    
    print("\n[✓] Anomaly detection complete!")
