# 🚀 QUICK START GUIDE

## Industrial Defect Detection System
### 30% Implementation - Dataset & Code Structure

---

## ✅ What's Included

This is a **complete code structure** for your industrial defect detection project with:

1. ✅ **Vision Transformer Model** (`model.py`)
2. ✅ **Dataset Loading** (`data_loader.py`)
3. ✅ **Active Learning System** (`active_learning.py`)
4. ✅ **Training Script** (`train.py`)
5. ✅ **Inference Engine** (`inference.py`)
6. ✅ **Arduino Control** (`arduino_comm.py` + `arduino_servo.ino`)
7. ✅ **Web Dashboard** (`app.py` + HTML/CSS)

---

## 📁 Project Structure Created

```
industry-bottle-detction/
├── 📝 Core Python Files
│   ├── app.py                  # Flask dashboard
│   ├── model.py                # Vision Transformer
│   ├── data_loader.py          # Dataset handler
│   ├── active_learning.py      # Active learning
│   ├── train.py                # Training script
│   ├── inference.py            # Real-time inference
│   ├── arduino_comm.py         # Arduino communication
│   ├── system_integration.py   # End-to-end example
│   └── start.py                # Quick start script
│
├── 🎨 Web Dashboard
│   ├── templates/
│   │   └── index.html          # Dashboard UI
│   └── static/
│       └── style.css           # Styling
│
├── 🤖 Arduino
│   └── arduino_servo.ino       # Servo control
│
├── 📊 Data Folders
│   ├── dataset/
│   │   ├── defect/            # Put defect images here
│   │   ├── normal/            # Put normal images here
│   │   └── unlabeled/         # Put unlabeled images here
│   ├── checkpoints/           # Model saves here
│   └── selected_for_labeling/ # Active learning output
│
└── 📋 Documentation
    ├── README.md              # Full documentation
    ├── requirements.txt       # Dependencies
    └── QUICKSTART.md          # This file
```

---

## 🎯 STEP-BY-STEP USAGE

### STEP 1: Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows

# Install packages
pip install -r requirements.txt
```

**Note:** This will install:
- PyTorch (for deep learning)
- Transformers (for Vision Transformer)
- Flask (for dashboard)
- PySerial (for Arduino)
- Other utilities

---

### STEP 2: Prepare Dataset

You have TWO options:

#### Option A: Use MVTec AD Dataset (Industrial Standard)
1. Visit: https://www.mvtec.com/company/research/datasets/mvtec-ad
2. Download "bottle" or any category
3. Extract to `mvtec_ad/bottle/`
4. Run: `python data_loader.py` to test

#### Option B: Use Your Own Images
1. Add defect images → `dataset/defect/`
2. Add normal images → `dataset/normal/`
3. Add unlabeled images → `dataset/unlabeled/`

**Image formats:** `.png`, `.jpg`, `.jpeg`, `.bmp`

---

### STEP 3: Run Dashboard

```bash
python start.py
```

OR

```bash
python app.py
```

**Open browser:** http://localhost:5000

The dashboard shows:
- 📊 Dataset statistics
- 📈 Model performance
- 🔍 Inference simulator
- 📝 Setup instructions

---

### STEP 4: Test Individual Components

#### Test Model
```bash
python model.py
```
- Creates Vision Transformer
- Tests forward pass
- Tests attention extraction

#### Test Dataset Loading
```bash
python data_loader.py
```
- Creates data loaders
- Shows dataset info
- Tests augmentation

#### Test Inference
```bash
python inference.py
```
- Simulates real-time inference
- Shows prediction results
- Measures inference time

#### Test Active Learning
```bash
python active_learning.py
```
- Computes uncertainty scores
- Selects uncertain samples
- Prepares for labeling

#### Test Arduino
```bash
python arduino_comm.py
```
- Detects Arduino port
- Tests servo commands
- Simulates sorting

---

### STEP 5: Train Model (When Ready)

```bash
python train.py
```

**Current Status:** Training code is **STRUCTURE ONLY**
- ✅ Dataset loading works
- ✅ Training loop structure ready
- ⚠️ Actual training code commented out

**To enable actual training:**
1. Add training dataset
2. Uncomment training code in `train_epoch()` method
3. Run `python train.py`

---

### STEP 6: Run End-to-End System

```bash
python system_integration.py
```

This simulates the complete production workflow:
1. 📷 Image capture
2. 🔍 Defect detection
3. 📊 Display results
4. 🔧 Servo sorting

---

## 🤖 Arduino Setup

### Hardware
- **Servo:** Connect to Pin 9
- **Power:** 5V and GND
- **Positions:**
  - 0° = Defect bin
  - 90° = Neutral
  - 180° = Normal path

### Software
1. Open Arduino IDE
2. Load `arduino_servo.ino`
3. Select board and COM port
4. Click Upload

### Test Connection
```bash
python arduino_comm.py
```

---

## 📊 Active Learning Workflow

### Iteration 1:
```bash
# 1. Train initial model
python train.py

# 2. Add unlabeled images to dataset/unlabeled/

# 3. Run active learning
python active_learning.py

# 4. Check selected_for_labeling/iteration_0/

# 5. Label images manually

# 6. Move to dataset/defect/ or dataset/normal/

# 7. Repeat from step 1
```

---

## 🎓 Features Implemented (30%)

### ✅ What Works Now
1. **Dataset Handling**
   - Load images from folders
   - Data augmentation
   - Train/val split
   - Batch loading

2. **Model Architecture**
   - Vision Transformer
   - Attention extraction
   - Binary classification
   - Pretrained weights

3. **Active Learning**
   - Attention entropy
   - Sample selection
   - Uncertainty ranking
   - Iterative labeling

4. **Inference**
   - Real-time prediction
   - Confidence scores
   - Batch processing

5. **Arduino Integration**
   - Serial communication
   - Servo control
   - Auto-detection

6. **Dashboard**
   - Stats monitoring
   - Live updates
   - Inference simulator
   - Modern UI

### ⏳ What's Next (70%)
1. **Actual Model Training**
   - Implement training loops
   - Optimize hyperparameters
   - Track metrics

2. **Data Collection**
   - Gather real industrial images
   - Label dataset
   - Augment data

3. **Performance Tuning**
   - Fine-tune model
   - Optimize inference speed
   - Improve accuracy

4. **Hardware Integration**
   - Connect camera
   - Set up conveyor belt
   - Deploy Arduino

5. **Testing & Validation**
   - Test on real defects
   - Measure accuracy
   - Validate sorting

---

## 🐛 Troubleshooting

### "No module named 'torch'"
```bash
pip install torch torchvision
```

### "No Arduino detected"
- Check USB connection
- Install CH340 driver
- Verify COM port in Device Manager

### "Dataset is empty"
Add images to `dataset/defect/` and `dataset/normal/`

### Dashboard won't start
```bash
pip install flask
python app.py
```

---

## 📝 Code Overview

### `model.py` - Vision Transformer
- Uses HuggingFace ViT
- Extracts attention maps
- Binary classification (defect/normal)
- **Key Function:** `extract_attention_maps()` for active learning

### `data_loader.py` - Dataset
- Custom PyTorch Dataset
- Image augmentation
- Labeled + unlabeled support
- **Key Function:** `create_dataloaders()`

### `active_learning.py` - Active Learning
- Attention entropy calculation
- Uncertainty ranking
- Sample selection strategies
- **Key Function:** `active_learning_loop()`

### `inference.py` - Inference
- Real-time classification
- Image preprocessing
- Batch prediction
- **Key Function:** `predict()`

### `arduino_comm.py` - Arduino
- Serial communication
- Auto port detection
- Servo commands
- **Key Functions:** `sort_defect()`, `sort_normal()`

### `app.py` - Dashboard
- Flask web server
- REST API endpoints
- Real-time stats
- **Endpoint:** http://localhost:5000

---

## 🎯 Project Goals

This project demonstrates:
1. ✅ **Deep Learning:** Vision Transformer for classification
2. ✅ **Active Learning:** Intelligent sample selection
3. ✅ **Computer Vision:** Attention-driven defect detection
4. ✅ **IoT Integration:** Arduino automated sorting
5. ✅ **Web Development:** Real-time monitoring dashboard

---

## 📞 Next Steps

1. **Test All Components:**
   ```bash
   python model.py
   python data_loader.py
   python inference.py
   python arduino_comm.py
   ```

2. **Add Dataset:**
   - Download MVTec AD, OR
   - Use your own industrial images

3. **Run Dashboard:**
   ```bash
   python start.py
   ```

4. **Implement Training:**
   - Add real images
   - Uncomment training code
   - Train model

5. **Deploy System:**
   - Connect hardware
   - Test end-to-end
   - Document results

---

## 🏆 Success Criteria

Your 30% implementation is **COMPLETE** when:
- ✅ All Python files created
- ✅ Dashboard runs successfully
- ✅ Dataset structure ready
- ✅ Code is well-documented
- ✅ Components are testable

**You can now:**
- Show the code structure
- Demonstrate the dashboard
- Explain the workflow
- Run component tests

---

## 📚 Resources

- **Vision Transformers:** https://huggingface.co/docs/transformers/model_doc/vit
- **MVTec AD Dataset:** https://www.mvtec.com/company/research/datasets/mvtec-ad
- **PyTorch:** https://pytorch.org/tutorials/
- **Flask:** https://flask.palletsprojects.com/
- **Arduino:** https://www.arduino.cc/reference/en/

---

**Ready to run? Execute:**
```bash
python start.py
```

**Good luck with your project! 🚀**
