"""
End-to-End System Integration Example
Shows how all components work together
"""

from model import create_model
from inference import InferenceEngine
from arduino_comm import ArduinoController
import time

def run_production_system():
    """
    Simulated production line workflow
    """
    print("\n" + "="*60)
    print("PRODUCTION SYSTEM SIMULATION")
    print("="*60 + "\n")
    
    # Initialize components
    print("1. Initializing inference engine...")
    inference_engine = InferenceEngine(threshold=0.5)
    
    print("\n2. Connecting to Arduino...")
    arduino = ArduinoController()
    
    print("\n3. System ready for production!\n")
    print("="*60)
    print("PRODUCTION LINE WORKFLOW")
    print("="*60)
    
    # Simulate 5 products
    from PIL import Image
    import random
    
    for i in range(5):
        print(f"\n--- Product #{i+1} ---")
        
        # Step 1: Capture image (simulated)
        print("  📷 Capturing image...")
        test_image = Image.new('RGB', (224, 224), 
                              color=(random.randint(0, 255), 
                                   random.randint(0, 255), 
                                   random.randint(0, 255)))
        time.sleep(0.5)
        
        # Step 2: Run inference
        print("  🔍 Running defect detection...")
        result = inference_engine.predict(test_image)
        
        # Step 3: Display results
        print(f"  📊 Result: {'DEFECT' if result['is_defect'] else 'NORMAL'}")
        print(f"     Confidence: {result['confidence']*100:.1f}%")
        print(f"     Inference time: {result['inference_time_ms']:.1f}ms")
        
        # Step 4: Automated sorting
        print(f"  🔧 Servo action: {result['servo_action']}")
        if result['is_defect']:
            arduino.sort_defect()
        else:
            arduino.sort_normal()
        
        time.sleep(1)
    
    print("\n" + "="*60)
    print("PRODUCTION RUN COMPLETE")
    print("="*60)
    
    arduino.close()

if __name__ == '__main__':
    run_production_system()
