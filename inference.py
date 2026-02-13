"""
Real-time Inference Pipeline
Capture image → model inference → defect decision
"""

import torch
from PIL import Image
import numpy as np
from torchvision import transforms
from model import DefectDetectionViT
import time

class InferenceEngine:
    """Real-time inference for defect detection"""
    
    def __init__(self, model_path=None, device='cuda', threshold=0.5):
        self.device = device if torch.cuda.is_available() else 'cpu'
        self.threshold = threshold
        
        # Load model
        from model import create_model
        self.model = create_model(pretrained=True, device=self.device)
        
        if model_path and os.path.exists(model_path):
            checkpoint = torch.load(model_path, map_location=self.device)
            self.model.load_state_dict(checkpoint['model_state_dict'])
            print(f"✓ Loaded model from {model_path}")
        
        self.model.eval()
        
        # Image preprocessing
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        print(f"Inference Engine Ready | Device: {self.device} | Threshold: {threshold}")
    
    def preprocess_image(self, image):
        """Preprocess image for model input"""
        if isinstance(image, str):
            image = Image.open(image).convert('RGB')
        elif isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        
        return self.transform(image).unsqueeze(0).to(self.device)
    
    def predict(self, image):
        """Run inference on image"""
        start_time = time.time()
        
        # Preprocess
        img_tensor = self.preprocess_image(image)
        
        # Inference
        with torch.no_grad():
            prediction = self.model.get_prediction(img_tensor, threshold=self.threshold)
        
        inference_time = (time.time() - start_time) * 1000
        
        result = {
            'is_defect': bool(prediction['predictions'][0].item()),
            'defect_probability': float(prediction['defect_probability'][0].item()),
            'confidence': float(prediction['confidence'][0].item()),
            'inference_time_ms': inference_time,
            'servo_action': 'DEFECT_BIN' if prediction['predictions'][0].item() == 1 else 'NORMAL_PATH'
        }
        
        return result
    
    def predict_batch(self, images):
        """Run inference on batch of images"""
        tensors = [self.preprocess_image(img) for img in images]
        batch = torch.cat(tensors, dim=0)
        
        with torch.no_grad():
            predictions = self.model.get_prediction(batch, threshold=self.threshold)
        
        results = []
        for i in range(len(images)):
            results.append({
                'is_defect': bool(predictions['predictions'][i].item()),
                'defect_probability': float(predictions['defect_probability'][i].item()),
                'confidence': float(predictions['confidence'][i].item())
            })
        
        return results


import os

if __name__ == '__main__':
    print("\n" + "="*60 + "\nINFERENCE ENGINE TEST\n" + "="*60)
    
    engine = InferenceEngine(threshold=0.5)
    
    # Create dummy test image
    dummy_img = Image.new('RGB', (224, 224), color='red')
    result = engine.predict(dummy_img)
    
    print(f"\nTest Result:")
    print(f"  Defect: {result['is_defect']}")
    print(f"  Probability: {result['defect_probability']:.4f}")
    print(f"  Confidence: {result['confidence']:.4f}")
    print(f"  Inference Time: {result['inference_time_ms']:.2f}ms")
    print(f"  Servo Action: {result['servo_action']}")
    
    print("\n" + "="*60 + "\nTEST COMPLETE\n" + "="*60)
