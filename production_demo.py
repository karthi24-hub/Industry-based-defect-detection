"""
Production Demo - Complete Workflow
Shows camera capture → defect detection → routing decision
"""

from camera_capture import CameraCapture
from simple_detector import DefectDetector
from PIL import Image
import os
import time

def demo_with_camera():
    """Demo with live camera capture"""
    print("\n" + "="*60)
    print("PRODUCTION DEMO - CAMERA MODE")
    print("="*60)
    
    # Initialize components
    print("\n1. Initializing camera...")
    camera = CameraCapture(camera_id=0, save_dir='./production_images')
    
    print("\n2. Initializing defect detector...")
    detector = DefectDetector(threshold=0.5)
    
    print("\n" + "="*60)
    print("READY FOR PRODUCTION!")
    print("="*60)
    
    try:
        while True:
            print("\n" + "-"*60)
            print("Options:")
            print("  1. Capture and inspect single product")
            print("  2. Live preview mode (press 'c' to inspect)")
            print("  3. Batch inspection (5 products)")
            print("  4. Exit")
            print("-"*60)
            
            choice = input("\nEnter choice (1-4): ").strip()
            
            if choice == '1':
                # Single inspection
                print("\n📷 Capturing product image...")
                image = camera.capture_image(save=True)
                
                if image:
                    print("\n🔍 Analyzing product...")
                    result = detector.detect_and_display(image)
                    
                    # Simulate routing
                    print("\n⏳ Processing routing decision...")
                    time.sleep(1)
                    
                    if result['is_defect']:
                        print("🔴 ROUTING TO: Defect Department")
                    else:
                        print("✅ ROUTING TO: Next Production Stage")
            
            elif choice == '2':
                # Live preview
                print("\n📹 Starting live preview...")
                image = camera.live_preview()
                
                if image:
                    print("\n🔍 Analyzing product...")
                    result = detector.detect_and_display(image)
            
            elif choice == '3':
                # Batch inspection
                print("\n📷 Batch inspection mode...")
                images = camera.capture_batch(num_images=5, interval_seconds=2)
                
                if images:
                    print("\n🔍 Analyzing batch...")
                    results = detector.detect_batch(images)
            
            elif choice == '4':
                break
            
            else:
                print("❌ Invalid choice!")
    
    finally:
        camera.release()
        print("\n✓ Camera released")


def demo_with_dataset():
    """Demo with dataset images"""
    print("\n" + "="*60)
    print("PRODUCTION DEMO - DATASET MODE")
    print("="*60)
    
    # Initialize detector
    print("\nInitializing defect detector...")
    detector = DefectDetector(threshold=0.5)
    
    # Check for dataset
    dataset_dirs = ['./dataset/defect', './dataset/normal', './dataset/unlabeled']
    
    all_images = []
    for dir_path in dataset_dirs:
        if os.path.exists(dir_path):
            for filename in os.listdir(dir_path):
                if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                    all_images.append(os.path.join(dir_path, filename))
    
    if not all_images:
        print("\n⚠️  No images found in dataset folders!")
        print("\n💡 Add images to:")
        print("   - dataset/defect/")
        print("   - dataset/normal/")
        print("   - dataset/unlabeled/")
        print("\nUsing dummy images for demo instead...\n")
        
        # Create dummy images
        all_images = []
        for i in range(3):
            img = Image.new('RGB', (224, 224), 
                          color=(50+i*50, 100+i*30, 150-i*40))
            path = f'./temp_demo_{i}.jpg'
            img.save(path)
            all_images.append(path)
    
    print(f"\n✓ Found {len(all_images)} images")
    
    # Process images
    if len(all_images) > 0:
        print("\n" + "="*60)
        print("PROCESSING IMAGES")
        print("="*60)
        
        for i, img_path in enumerate(all_images[:10]):  # Process up to 10
            print(f"\n{'='*60}")
            print(f"Image {i+1}/{min(len(all_images), 10)}: {os.path.basename(img_path)}")
            print(f"{'='*60}")
            
            result = detector.detect_and_display(img_path)
            
            # Simulate processing time
            time.sleep(0.5)
        
        # Clean up temp files
        for img_path in all_images:
            if 'temp_demo_' in img_path and os.path.exists(img_path):
                os.remove(img_path)


def quick_demo():
    """Quick demonstration with simulated data"""
    print("\n" + "="*60)
    print("QUICK DEMO - SIMULATED PRODUCTION LINE")
    print("="*60)
    
    # Initialize detector
    detector = DefectDetector(threshold=0.5)
    
    print("\n🏭 Simulating 10 products on production line...\n")
    
    # Simulate 10 products
    import random
    results = []
    
    for i in range(10):
        print(f"\n{'='*60}")
        print(f"PRODUCT #{i+1}")
        print(f"{'='*60}")
        
        # Create random test image
        color = (random.randint(50, 200), 
                random.randint(50, 200), 
                random.randint(50, 200))
        img = Image.new('RGB', (224, 224), color=color)
        
        # Detect
        result = detector.detect(img)
        results.append(result)
        
        # Print result
        detector.print_result(result)
        
        # Simulate conveyor belt
        time.sleep(0.5)
    
    # Final summary
    print("\n" + "="*60)
    print("PRODUCTION RUN COMPLETE")
    print("="*60)
    
    defect_count = sum(1 for r in results if r['is_defect'])
    
    print(f"\n📊 STATISTICS:")
    print(f"   Total Products:     {len(results)}")
    print(f"   Defects Found:      {defect_count}")
    print(f"   Quality Approved:   {len(results) - defect_count}")
    print(f"   Defect Rate:        {defect_count/len(results)*100:.1f}%")
    
    print(f"\n📋 ROUTING SUMMARY:")
    print(f"   → Defect Dept:      {defect_count} products")
    print(f"   → Next Stage:       {len(results) - defect_count} products")
    
    print("\n" + "="*60 + "\n")


def main():
    """Main menu"""
    print("\n" + "#"*60)
    print("#" + " "*58 + "#")
    print("#" + "  INDUSTRIAL DEFECT DETECTION - PRODUCTION DEMO".center(58) + "#")
    print("#" + " "*58 + "#")
    print("#"*60)
    
    while True:
        print("\n" + "="*60)
        print("SELECT DEMO MODE")
        print("="*60)
        print("  1. Camera Mode (capture from camera)")
        print("  2. Dataset Mode (process dataset images)")
        print("  3. Quick Demo (simulated production line)")
        print("  4. Exit")
        print("="*60)
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            demo_with_camera()
        elif choice == '2':
            demo_with_dataset()
        elif choice == '3':
            quick_demo()
        elif choice == '4':
            break
        else:
            print("❌ Invalid choice!")
    
    print("\n" + "="*60)
    print("DEMO COMPLETE - Thank you!")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
