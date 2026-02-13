"""
Camera Capture Module for Industrial Product Inspection
Captures images from webcam or industrial camera
"""

import cv2
import numpy as np
from PIL import Image
import os
from datetime import datetime

class CameraCapture:
    """Capture images from camera for defect detection"""
    
    def __init__(self, camera_id=0, save_dir='./captured_images'):
        """
        Initialize camera
        
        Args:
            camera_id: Camera index (0 for default webcam)
            save_dir: Directory to save captured images
        """
        self.camera_id = camera_id
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
        
        # Initialize camera
        self.cap = cv2.VideoCapture(camera_id)
        
        if not self.cap.isOpened():
            print(f"⚠️  Camera {camera_id} not available. Using simulation mode.")
            self.cap = None
        else:
            print(f"✓ Camera {camera_id} initialized successfully")
    
    def capture_image(self, save=True):
        """
        Capture a single image from camera
        
        Args:
            save: Whether to save the captured image
        
        Returns:
            PIL Image or None
        """
        if self.cap is None:
            # Simulation mode - create dummy image
            print("📷 [SIMULATION] Creating dummy image...")
            img = Image.new('RGB', (640, 480), color=(100, 150, 200))
            
            if save:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"captured_{timestamp}.jpg"
                filepath = os.path.join(self.save_dir, filename)
                img.save(filepath)
                print(f"✓ Saved to: {filepath}")
            
            return img
        
        # Capture from real camera
        ret, frame = self.cap.read()
        
        if not ret:
            print("❌ Failed to capture image")
            return None
        
        # Convert BGR to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        
        if save:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"captured_{timestamp}.jpg"
            filepath = os.path.join(self.save_dir, filename)
            img.save(filepath)
            print(f"✓ Image captured and saved to: {filepath}")
        
        return img
    
    def live_preview(self):
        """
        Show live camera preview
        Press 'c' to capture, 'q' to quit
        
        Returns:
            Captured image or None
        """
        if self.cap is None:
            print("⚠️  Camera not available. Cannot show preview.")
            return self.capture_image(save=True)
        
        print("\n" + "="*60)
        print("LIVE CAMERA PREVIEW")
        print("="*60)
        print("Controls:")
        print("  - Press 'c' to CAPTURE image")
        print("  - Press 'q' to QUIT")
        print("="*60 + "\n")
        
        captured_img = None
        
        while True:
            ret, frame = self.cap.read()
            
            if not ret:
                print("❌ Failed to read frame")
                break
            
            # Display frame
            cv2.imshow('Camera Preview - Press C to Capture, Q to Quit', frame)
            
            # Handle key press
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('c') or key == ord('C'):
                # Capture image
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                captured_img = Image.fromarray(frame_rgb)
                
                # Save image
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"captured_{timestamp}.jpg"
                filepath = os.path.join(self.save_dir, filename)
                captured_img.save(filepath)
                
                print(f"✓ Image captured and saved to: {filepath}")
                
                # Flash effect
                cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), 
                            (255, 255, 255), -1)
                cv2.imshow('Camera Preview - Press C to Capture, Q to Quit', frame)
                cv2.waitKey(200)
            
            elif key == ord('q') or key == ord('Q'):
                print("Exiting camera preview...")
                break
        
        cv2.destroyAllWindows()
        return captured_img
    
    def capture_batch(self, num_images=10, interval_seconds=2):
        """
        Capture multiple images with time interval
        
        Args:
            num_images: Number of images to capture
            interval_seconds: Time interval between captures
        
        Returns:
            List of captured images
        """
        import time
        
        print(f"\n📷 Capturing {num_images} images (interval: {interval_seconds}s)...")
        images = []
        
        for i in range(num_images):
            print(f"\nCapturing image {i+1}/{num_images}...")
            img = self.capture_image(save=True)
            
            if img:
                images.append(img)
            
            if i < num_images - 1:
                print(f"Waiting {interval_seconds} seconds...")
                time.sleep(interval_seconds)
        
        print(f"\n✓ Captured {len(images)} images")
        return images
    
    def release(self):
        """Release camera resources"""
        if self.cap is not None:
            self.cap.release()
            cv2.destroyAllWindows()
            print("✓ Camera released")


def main():
    """Test camera capture"""
    print("\n" + "="*60)
    print("CAMERA CAPTURE TEST")
    print("="*60)
    
    # Initialize camera
    camera = CameraCapture(camera_id=0)
    
    # Menu
    while True:
        print("\n" + "-"*60)
        print("Options:")
        print("  1. Capture single image")
        print("  2. Live preview (press 'c' to capture)")
        print("  3. Capture batch (5 images)")
        print("  4. Exit")
        print("-"*60)
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            img = camera.capture_image(save=True)
            if img:
                print(f"Image size: {img.size}")
        
        elif choice == '2':
            img = camera.live_preview()
            if img:
                print(f"Captured image size: {img.size}")
        
        elif choice == '3':
            images = camera.capture_batch(num_images=5, interval_seconds=2)
            print(f"Captured {len(images)} images")
        
        elif choice == '4':
            break
        
        else:
            print("Invalid choice!")
    
    # Cleanup
    camera.release()
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
