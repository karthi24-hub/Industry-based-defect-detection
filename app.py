"""
Dashboard for Industrial Defect Detection using Vision Transformers
Attention-Driven Active Learning System
"""

from flask import Flask, render_template, request, jsonify
import os
import json
from datetime import datetime

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
DATASET_FOLDER = 'dataset'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DATASET_FOLDER, exist_ok=True)

# Global stats
stats = {
    'total_images': 0,
    'defect_images': 0,
    'normal_images': 0,
    'unlabeled_images': 0,
    'model_accuracy': 0.0,
    'active_learning_iteration': 0,
    'uncertain_samples': 0
}

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/stats')
def get_stats():
    """Get current system statistics"""
    # Update stats from dataset
    update_stats()
    return jsonify(stats)

@app.route('/api/dataset/info')
def dataset_info():
    """Get dataset information"""
    info = {
        'labeled_count': stats['defect_images'] + stats['normal_images'],
        'unlabeled_count': stats['unlabeled_images'],
        'total_count': stats['total_images'],
        'defect_ratio': stats['defect_images'] / max(stats['total_images'], 1)
    }
    return jsonify(info)

@app.route('/api/active_learning/status')
def active_learning_status():
    """Get active learning status"""
    status = {
        'iteration': stats['active_learning_iteration'],
        'uncertain_samples': stats['uncertain_samples'],
        'ready_for_labeling': stats['uncertain_samples'] > 0
    }
    return jsonify(status)

@app.route('/api/model/performance')
def model_performance():
    """Get model performance metrics"""
    performance = {
        'accuracy': stats['model_accuracy'],
        'precision': 0.0,
        'recall': 0.0,
        'f1_score': 0.0,
        'training_samples': stats['defect_images'] + stats['normal_images']
    }
    return jsonify(performance)

@app.route('/api/inference/simulate', methods=['POST'])
def simulate_inference():
    """Simulate inference on an image"""
    data = request.json
    
    # Simulated response
    response = {
        'prediction': 'DEFECT' if data.get('simulate_defect', False) else 'NORMAL',
        'confidence': 0.85,
        'servo_action': 'ROTATE_LEFT' if data.get('simulate_defect', False) else 'ROTATE_RIGHT',
        'attention_map_available': True
    }
    
    return jsonify(response)

def update_stats():
    """Update statistics from dataset folders"""
    global stats
    
    defect_path = os.path.join(DATASET_FOLDER, 'defect')
    normal_path = os.path.join(DATASET_FOLDER, 'normal')
    unlabeled_path = os.path.join(DATASET_FOLDER, 'unlabeled')
    
    stats['defect_images'] = len(os.listdir(defect_path)) if os.path.exists(defect_path) else 0
    stats['normal_images'] = len(os.listdir(normal_path)) if os.path.exists(normal_path) else 0
    stats['unlabeled_images'] = len(os.listdir(unlabeled_path)) if os.path.exists(unlabeled_path) else 0
    stats['total_images'] = stats['defect_images'] + stats['normal_images'] + stats['unlabeled_images']

if __name__ == '__main__':
    print("=" * 60)
    print("Industrial Defect Detection Dashboard")
    print("Attention-Driven Active Learning System")
    print("=" * 60)
    print("\nStarting server...")
    print("Dashboard URL: http://localhost:5000")
    print("\nPress CTRL+C to stop the server")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
