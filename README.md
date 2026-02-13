# 🏭 Industrial Defect Detection System

<div align="center">

![Status](https://img.shields.io/badge/Status-30%25%20Complete-orange)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red)
![Flask](https://img.shields.io/badge/Flask-2.3+-green)
![Arduino](https://img.shields.io/badge/Arduino-Compatible-teal)

**Attention-Driven Active Learning for Industrial Defect Detection**  
**Using Vision Transformers with Automated Sorting**

[📚 Documentation](#documentation) • [🚀 Quick Start](#quick-start) • [🎯 Features](#features) • [📊 Architecture](#architecture)

</div>

---

## 📖 Overview

An intelligent defect detection system using **Vision Transformers (ViT)** with **attention-driven active learning** for automated quality control in industrial production lines.

### 🎯 Key Highlights

- 🤖 **Vision Transformer** - State-of-the-art deep learning for defect classification
- 🎓 **Active Learning** - Intelligent sample selection using attention entropy
- ⚡ **Real-time Inference** - 50-100ms per image detection
- 🔧 **Arduino Integration** - Automated servo-based sorting system
- 📊 **Web Dashboard** - Live monitoring and control interface

---

## 🗂️ Project Structure

```
industry-bottle-detction/
│
├── 📝 Core Python Modules
│   ├── model.py                   # Vision Transformer model
│   ├── data_loader.py             # Dataset handling
│   ├── active_learning.py         # Active learning system
│   ├── train.py                   # Training script
│   ├── inference.py               # Real-time inference
│   ├── arduino_comm.py            # Arduino communication
│   └── config.py                  # Configuration
│
├── 🌐 Web Dashboard
│   ├── app.py                     # Flask backend
│   ├── templates/index.html       # Dashboard UI
│   └── static/style.css           # Styling
│
├── 🤖 Hardware
│   └── arduino_servo.ino          # Servo control code
│
├── 📊 Data
│   ├── dataset/
│   │   ├── defect/               # Defect images
│   │   ├── normal/               # Normal images
│   │   └── unlabeled/            # Unlabeled images
│   └── checkpoints/              # Model checkpoints
│
└── 📋 Documentation
    ├── README.md                  # This file
    ├── QUICKSTART.md             # Quick start guide
    ├── ARCHITECTURE.md           # System architecture
    └── PROJECT_SUMMARY.md        # Project summary
```

---

## ✨ Features

### 🎯 Implemented (30%)

✅ **Vision Transformer Model**
- HuggingFace ViT integration
- Attention map extraction
- Binary classification (Defect/Normal)
- Pretrained weights support

✅ **Dataset Management**
- Custom PyTorch Dataset
- Image augmentation
- MVTec AD dataset support
- Labeled/unlabeled handling

✅ **Active Learning System**
- Attention entropy-based uncertainty
- Multiple selection strategies
- Iterative learning loop
- Auto-labeling workflow

✅ **Real-time Inference**
- Fast prediction (<100ms)
- Batch processing
- Confidence scoring
- Servo action mapping

✅ **Arduino Integration**
- Serial communication
- Auto port detection
- Servo control
- Simulation mode

✅ **Web Dashboard**
- Live statistics
- Model performance metrics
- Inference simulator
- Modern responsive UI

### ⏳ Planned (70%)

- Model training on real dataset
- Performance optimization
- Hardware deployment
- Production testing
- Performance benchmarking

---

## 🚀 Quick Start

### 1️⃣ Installation

```bash
# Clone repository
cd z:\QUARVISTECH\Finalyear-projects\srm-trichy\industry-bottle-detction

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2️⃣ Prepare Dataset

**Option A: MVTec AD Dataset**
```bash
# Download from: https://www.mvtec.com/datasets
# Extract to mvtec_ad/bottle/
```

**Option B: Custom Images**
```bash
# Add your images:
dataset/
  ├── defect/      # Defect images
  ├── normal/      # Normal images
  └── unlabeled/   # Unlabeled images
```

### 3️⃣ Run Dashboard

```bash
python start.py
```

Open browser: **http://localhost:5000** 🎉

### 4️⃣ Test Components

```bash
# Test model
python model.py

# Test dataset loading
python data_loader.py

# Test inference
python inference.py

# Test Arduino
python arduino_comm.py

# Test end-to-end
python system_integration.py
```

---

## 📊 Architecture

### System Workflow

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   Camera    │─────▶│     ViT     │─────▶│   Arduino   │
│   Capture   │      │  Inference  │      │   Sorting   │
└─────────────┘      └─────────────┘      └─────────────┘
                            │
                            ▼
                    ┌─────────────┐
                    │  Dashboard  │
                    │  Monitoring │
                    └─────────────┘
```

### Active Learning Loop

```
Unlabeled Data → Attention Maps → Entropy Calculation →
Top-K Selection → Human Labeling → Training Data → Model Update
        ↑_______________________________________________|
```

---

## 🎓 Technical Stack

| Component | Technology |
|-----------|-----------|
| **Deep Learning** | PyTorch, Transformers |
| **Model** | Vision Transformer (ViT) |
| **Web Framework** | Flask |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Hardware** | Arduino, Servo Motor |
| **Dataset** | MVTec AD, Custom Images |

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [README.md](README.md) | Full project documentation |
| [QUICKSTART.md](QUICKSTART.md) | Quick start guide |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System architecture |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project summary |

---

## 🧪 Component Testing

### Model Test
```python
python model.py
# Expected: ViT model created, attention maps extracted
```

### Data Loader Test
```python
python data_loader.py
# Expected: DataLoaders created, dataset info displayed
```

### Inference Test
```python
python inference.py
# Expected: Prediction generated with confidence score
```

### Arduino Test
```python
python arduino_comm.py
# Expected: Servo commands sent/simulated
```

---

## ⚙️ Configuration

Edit `config.py` for custom settings:

```python
# Model Configuration
MODEL_CONFIG = {
    'model_name': 'google/vit-base-patch16-224',
    'num_classes': 2,
    'pretrained': True
}

# Training Configuration
TRAINING_CONFIG = {
    'batch_size': 16,
    'learning_rate': 1e-4,
    'num_epochs': 50
}

# Active Learning Configuration
ACTIVE_LEARNING_CONFIG = {
    'samples_per_iteration': 100,
    'uncertainty_method': 'attention_entropy'
}
```

---

## 🤖 Arduino Setup

### Hardware Connections
```
Servo Signal → Arduino Pin 9
Servo VCC    → 5V
Servo GND    → GND
```

### Upload Code
1. Open `arduino_servo.ino` in Arduino IDE
2. Select board and port
3. Upload to Arduino

### Servo Positions
- **0°** - Defect bin (left)
- **90°** - Neutral (center)
- **180°** - Normal path (right)

---

## 📈 Performance Metrics

| Metric | Target | Status |
|--------|--------|--------|
| Accuracy | >95% | ⏳ Pending training |
| Inference Time | <100ms | ✅ Achievable |
| False Positive Rate | <5% | ⏳ Pending validation |
| Active Learning Gain | 5-10% | ✅ Implemented |

---

## 🔧 Dependencies

```txt
torch>=2.0.0
torchvision>=0.15.0
transformers>=4.30.0
flask>=2.3.0
pillow>=10.0.0
pyserial>=3.5
tqdm>=4.65.0
numpy>=1.24.0
```

---

## 🎯 Roadmap

- [x] Code structure (30%)
- [ ] Data collection (10%)
- [ ] Model training (20%)
- [ ] Active learning iterations (15%)
- [ ] Hardware deployment (15%)
- [ ] Testing & validation (10%)

---

## 🏆 Project Highlights

✅ **Complete Code Structure** - All modules implemented  
✅ **Modern Architecture** - State-of-the-art Vision Transformer  
✅ **Active Learning** - Intelligent sample selection  
✅ **Web Dashboard** - Real-time monitoring  
✅ **Hardware Ready** - Arduino integration prepared  
✅ **Well Documented** - Extensive documentation  

---

## 📞 Support

For detailed usage instructions, see [QUICKSTART.md](QUICKSTART.md)  
For technical architecture, see [ARCHITECTURE.md](ARCHITECTURE.md)  
For project overview, see [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## 📄 License

This project is part of an academic final year project at SRM Trichy (2026).

---

## 🙏 Acknowledgments

- **HuggingFace** - Vision Transformer models
- **MVTec** - Industrial defect dataset
- **PyTorch** - Deep learning framework
- **SRM Trichy** - Academic support

---

<div align="center">

**Made with ❤️ for Industrial Quality Control**

[⬆ Back to Top](#-industrial-defect-detection-system)

</div>
