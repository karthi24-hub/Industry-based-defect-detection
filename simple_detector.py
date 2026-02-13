"""
Simplified Defect Detector
Clear DEFECT / NO DEFECT detection with routing indication
"""

import torch
from PIL import Image
import numpy as np
from torchvision import transforms
from model import create_model
import time

class DefectDetector:
    """
    Simple defect detector with clear output
    """
    
    def __init__(self, model_path=None, threshold=0.5):
        """
        Initialize detector
        
        Args:
            model_path: Path to trained model checkpoint
            threshold: Classification threshold (0.0-1.0)
        """
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.threshold = threshold
        
        print("\n" + "="*60)
        print("INITIALIZING DEFECT DETECTOR")
        print("="*60)
        print(f"Device: {self.device}")
        print(f"Threshold: {threshold}")
        
        # Load model
        try:
            self.model = create_model(pretrained=True, device=self.device)
            
            if model_path:
                checkpoint = torch.load(model_path, map_location=self.device)
                self.model.load_state_dict(checkpoint['model_state_dict'])
                print(f"✓ Loaded trained model from: {model_path}")
            else:
                print("⚠️  Using pretrained model (not fine-tuned for defects)")
        
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise
        
        self.model.eval()
        
        # Image preprocessing
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
        
        print("✓ Detector ready!")
        print("="*60 + "\n")
    
    def detect(self, image):
        """
        Detect defect in image
        
        Args:
            image: PIL Image, numpy array, or path to image file
        
        Returns:
            dict with detection results
        """
        start_time = time.time()
        
        # Load image if path provided
        if isinstance(image, str):
            image = Image.open(image).convert('RGB')
        elif isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        
        # Preprocess
        img_tensor = self.transform(image).unsqueeze(0).to(self.device)
        
        # Inference
        with torch.no_grad():
            prediction = self.model.get_prediction(img_tensor, threshold=self.threshold)
        
        # Extract results
        is_defect = bool(prediction['predictions'][0].item())
        defect_probability = float(prediction['defect_probability'][0].item())
        confidence = float(prediction['confidence'][0].item())
        
        # Determine routing
        if is_defect:
            routing = "DEFECT DEPARTMENT"
            status = "REJECT"
            color_code = "RED"
        else:
            routing = "QUALITY APPROVED"
            status = "ACCEPT"
            color_code = "GREEN"
        
        # Calculate inference time
        inference_time = (time.time() - start_time) * 1000  # ms
        
        result = {
            'status': status,
            'is_defect': is_defect,
            'routing': routing,
            'color_code': color_code,
            'defect_probability': defect_probability,
            'confidence': confidence,
            'inference_time_ms': inference_time
        }
        
        return result
    
    def print_result(self, result):
        """
        Print detection result in clear format
        
        Args:
            result: Detection result dictionary
        """
        print("\n" + "="*60)
        print("DETECTION RESULT")
        print("="*60)
        
        # Status banner
        if result['is_defect']:
            print("╔═══════════════════════════════════════════════════════════╗")
            print("║                    🔴 DEFECT DETECTED! 🔴                 ║")
            print("╚═══════════════════════════════════════════════════════════╝")
        else:
            print("╔═══════════════════════════════════════════════════════════╗")
            print("║                   ✅ NO DEFECT - GOOD! ✅                 ║")
            print("╚═══════════════════════════════════════════════════════════╝")
        
        print()
        print(f"Status:              {result['status']}")
        print(f"Routing:             → {result['routing']}")
        print(f"Defect Probability:  {result['defect_probability']*100:.2f}%")
        print(f"Confidence:          {result['confidence']*100:.2f}%")
        print(f"Inference Time:      {result['inference_time_ms']:.2f}ms")
        print("="*60)
        
        # Clear instruction
        if result['is_defect']:
            print("\n⚠️  ACTION REQUIRED:")
            print("   → Route this product to DEFECT DEPARTMENT")
            print("   → Product should be inspected/discarded")
        else:
            print("\n✓ ACTION:")
            print("   → Product passed quality check")
            print("   → Route to packaging/next stage")
        
        print()
    
    def detect_and_display(self, image):
        """
        Detect defect and print result
        
        Args:
            image: PIL Image, numpy array, or path to image file
        
        Returns:
            Detection result dictionary
        """
        result = self.detect(image)
        self.print_result(result)
        return result
    
    def detect_batch(self, image_list):
        """
        Detect defects in multiple images
        
        Args:
            image_list: List of images (PIL, numpy, or paths)
        
        Returns:
            List of detection results
        """
        results = []
        
        print("\n" + "="*60)
        print(f"BATCH DETECTION - {len(image_list)} IMAGES")
        print("="*60)
        
        defect_count = 0
        
        for i, image in enumerate(image_list):
            print(f"\n[{i+1}/{len(image_list)}] Processing...")
            
            result = self.detect(image)
            results.append(result)
            
            if result['is_defect']:
                defect_count += 1
            
            # Print compact result
            status_symbol = "🔴" if result['is_defect'] else "✅"
            print(f"{status_symbol} {result['status']} - "
                  f"Confidence: {result['confidence']*100:.1f}% - "
                  f"Routing: {result['routing']}")
        
        # Summary
        print("\n" + "="*60)
        print("BATCH SUMMARY")
        print("="*60)
        print(f"Total Images:     {len(image_list)}")
        print(f"Defects Found:    {defect_count} ({defect_count/len(image_list)*100:.1f}%)")
        print(f"Good Products:    {len(image_list)-defect_count}")
        print("="*60 + "\n")
        
        return results


def main():
    """Test defect detector"""
    print("\n" + "="*60)
    print("DEFECT DETECTOR TEST")
    print("="*60)
    
    # Initialize detector
    detector = DefectDetector(threshold=0.5)
    
    # Test with dummy image
    print("\n📸 Creating test image...")
    test_image = Image.new('RGB', (224, 224), color=(150, 100, 50))
    
    # Detect
    result = detector.detect_and_display(test_image)
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60)
    print("\n💡 To use with real images:")
    print("   detector = DefectDetector()")
    print("   result = detector.detect_and_display('path/to/image.jpg')")
    print()


if __name__ == '__main__':
    main()
