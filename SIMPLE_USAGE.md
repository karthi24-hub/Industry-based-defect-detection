# 🚀 SIMPLE USAGE GUIDE
## Industrial Defect Detection System

---

## ✨ QUICK START (3 Steps)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
pip install opencv-python  # For camera support
```

### 2️⃣ Run Demo
```bash
python production_demo.py
```

### 3️⃣ Choose Demo Mode
- **Option 1:** Camera Mode (capture from webcam)
- **Option 2:** Dataset Mode (process images from folders)
- **Option 3:** Quick Demo (simulated production line)

---

## 📸 CAMERA MODE

### Capture from Webcam
```python
from camera_capture import CameraCapture

# Initialize camera
camera = CameraCapture(camera_id=0)

# Capture single image
image = camera.capture_image(save=True)

# Live preview (press 'c' to capture)
image = camera.live_preview()

# Release camera
camera.release()
```

---

## 🔍 DEFECT DETECTION

### Detect Defect in Image
```python
from simple_detector import DefectDetector

# Initialize detector
detector = DefectDetector(threshold=0.5)

# Option 1: From file
result = detector.detect_and_display('path/to/image.jpg')

# Option 2: From PIL Image
from PIL import Image
img = Image.open('product.jpg')
result = detector.detect_and_display(img)

# Option 3: Batch detection
images = ['img1.jpg', 'img2.jpg', 'img3.jpg']
results = detector.detect_batch(images)
```

### Detection Result
```python
result = {
    'status': 'REJECT' or 'ACCEPT',
    'is_defect': True or False,
    'routing': 'DEFECT DEPARTMENT' or 'QUALITY APPROVED',
    'color_code': 'RED' or 'GREEN',
    'defect_probability': 0.85,  # 0.0 to 1.0
    'confidence': 0.92,          # 0.0 to 1.0
    'inference_time_ms': 67.3    # milliseconds
}
```

---

## 🏭 COMPLETE WORKFLOW

### Full Production Pipeline
```python
from camera_capture import CameraCapture
from simple_detector import DefectDetector

# Initialize
camera = CameraCapture()
detector = DefectDetector()

# Production loop
while True:
    # 1. Capture product image
    print("📷 Capturing product...")
    image = camera.capture_image()
    
    # 2. Detect defect
    print("🔍 Analyzing...")
    result = detector.detect(image)
    
    # 3. Display result
    detector.print_result(result)
    
    # 4. Route product
    if result['is_defect']:
        print("🔴 ROUTE TO: Defect Department")
        # Trigger Arduino/sorting mechanism
    else:
        print("✅ ROUTE TO: Next Stage")
        # Continue production line

# Cleanup
camera.release()
```

---

## 📊 OUTPUT EXAMPLES

### DEFECT DETECTED
```
═══════════════════════════════════════════════════════════
                    🔴 DEFECT DETECTED! 🔴
═══════════════════════════════════════════════════════════

Status:              REJECT
Routing:             → DEFECT DEPARTMENT
Defect Probability:  87.50%
Confidence:          92.30%
Inference Time:      67.34ms

⚠️  ACTION REQUIRED:
   → Route this product to DEFECT DEPARTMENT
   → Product should be inspected/discarded
```

### NO DEFECT
```
═══════════════════════════════════════════════════════════
                   ✅ NO DEFECT - GOOD! ✅
═══════════════════════════════════════════════════════════

Status:              ACCEPT
Routing:             → QUALITY APPROVED
Defect Probability:  15.20%
Confidence:          84.80%
Inference Time:      65.12ms

✓ ACTION:
   → Product passed quality check
   → Route to packaging/next stage
```

---

## 🎯 USE CASES

### 1. Single Product Inspection
```bash
python -c "
from simple_detector import DefectDetector
detector = DefectDetector()
detector.detect_and_display('product_image.jpg')
"
```

### 2. Batch Processing
```bash
python -c "
from simple_detector import DefectDetector
import glob

detector = DefectDetector()
images = glob.glob('dataset/unlabeled/*.jpg')
results = detector.detect_batch(images)
"
```

### 3. Live Camera Inspection
```bash
python -c "
from camera_capture import CameraCapture
from simple_detector import DefectDetector

camera = CameraCapture()
detector = DefectDetector()

img = camera.live_preview()  # Press 'c' to capture
if img:
    detector.detect_and_display(img)

camera.release()
"
```

---

## 🔧 CONFIGURATION

### Adjust Detection Threshold
```python
# Lower threshold = More sensitive (more defects detected)
detector = DefectDetector(threshold=0.3)

# Higher threshold = Less sensitive (stricter)
detector = DefectDetector(threshold=0.7)

# Default (balanced)
detector = DefectDetector(threshold=0.5)
```

### Use Trained Model
```python
# Load your trained model
detector = DefectDetector(
    model_path='./checkpoints/best_model.pth',
    threshold=0.5
)
```

### Change Camera
```python
# Use different camera
camera = CameraCapture(camera_id=1)  # Try 0, 1, 2, etc.
```

---

## 📁 INPUT OPTIONS

### Option A: Dataset Images
```
dataset/
  ├── defect/       # Put defect images here
  ├── normal/       # Put normal images here
  └── unlabeled/    # Put images to inspect here
```

### Option B: Camera Capture
- Webcam (camera_id=0)
- USB Camera (camera_id=1, 2, ...)
- Industrial Camera (configure in camera_capture.py)

### Option C: Single File
```python
result = detector.detect('path/to/image.jpg')
```

---

## 🎬 DEMO MODES

### 1. Quick Demo (Simulated)
```bash
python production_demo.py
# Choose option 3

# Simulates 10 products
# Shows detection results
# Displays statistics
```

### 2. Camera Demo
```bash
python production_demo.py
# Choose option 1

# Captures from camera
# Analyzes in real-time
# Shows routing decision
```

### 3. Dataset Demo
```bash
python production_demo.py
# Choose option 2

# Processes dataset images
# Batch analysis
# Summary statistics
```

---

## 📊 BATCH STATISTICS

When processing multiple images:
```
═══════════════════════════════════════════════════════════
BATCH SUMMARY
═══════════════════════════════════════════════════════════
Total Images:     50
Defects Found:    7 (14.0%)
Good Products:    43
═══════════════════════════════════════════════════════════
```

---

## 🔌 INTEGRATION

### With Arduino Sorting
```python
from simple_detector import DefectDetector
from arduino_comm import ArduinoController

detector = DefectDetector()
arduino = ArduinoController()

# Detect and sort
result = detector.detect(image)

if result['is_defect']:
    arduino.sort_defect()
else:
    arduino.sort_normal()
```

### With Dashboard
```python
# Dashboard already integrated
python app.py
# Visit: http://localhost:5000
```

---

## ⚡ QUICK COMMANDS

```bash
# Test camera
python camera_capture.py

# Test detector
python simple_detector.py

# Run production demo
python production_demo.py

# Start dashboard
python app.py
```

---

## 💡 TIPS

1. **Good Lighting:** Ensure consistent lighting for camera capture
2. **Image Quality:** Higher resolution = better detection
3. **Threshold Tuning:** Adjust threshold based on your needs
  - Low threshold: Catch more defects (more false positives)
  - High threshold: Only obvious defects (may miss some)
4. **Camera Position:** Keep camera at consistent distance/angle
5. **Background:** Use plain background for better detection

---

## 🐛 TROUBLESHOOTING

### Camera Not Working?
```python
# Check available cameras
python -c "
from camera_capture import CameraCapture
for i in range(5):
    camera = CameraCapture(camera_id=i)
    camera.release()
"
```

### Slow Detection?
- Use GPU: Install CUDA-enabled PyTorch
- Reduce image size in preprocessing
- Use batch processing for multiple images

### Low Accuracy?
- Train model on your specific dataset
- Collect more training images
- Adjust threshold

---

## 📞 SUPPORT

- **Full Documentation:** See README.md
- **Architecture:** See ARCHITECTURE.md
- **Quick Start:** See QUICKSTART.md

---

**Ready to detect defects? Run:**
```bash
python production_demo.py
```

✨ **Happy Detecting!** ✨
