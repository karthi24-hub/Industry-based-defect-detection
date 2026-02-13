# SYSTEM ARCHITECTURE OVERVIEW

## Industrial Defect Detection System
### Attention-Driven Active Learning with Vision Transformers

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    WEB DASHBOARD (Flask)                         │
│                        app.py                                    │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐ │
│  │   Dataset    │    Model     │   Active     │  Inference   │ │
│  │   Stats      │  Performance │  Learning    │  Simulator   │ │
│  └──────────────┴──────────────┴──────────────┴──────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐   ┌──────────┐
    │  DATA    │    │  MODEL   │   │INFERENCE │
    │ LOADER   │───▶│   ViT    │──▶│ ENGINE   │
    └──────────┘    └──────────┘   └──────────┘
           │               │               │
           │               │               │
           ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐   ┌──────────┐
    │ Dataset/ │    │Attention │   │  Servo   │
    │ defect/  │    │  Maps    │   │ Control  │
    │ normal/  │    │          │   │ Arduino  │
    │unlabeled/│    └──────────┘   └──────────┘
    └──────────┘           │               │
           │               │               │
           │               ▼               │
           │        ┌──────────┐           │
           │        │ ACTIVE   │           │
           └───────▶│LEARNING  │           │
                    │ Manager  │           │
                    └──────────┘           │
                           │               │
                           ▼               ▼
                    ┌──────────┐   ┌──────────┐
                    │ Selected │   │ Physical │
                    │ Samples  │   │ Sorting  │
                    └──────────┘   └──────────┘
```

---

## 📊 Data Flow

### 1. TRAINING PIPELINE
```
Images (dataset/defect, dataset/normal)
    │
    ▼
data_loader.py → DataLoader (batch, augment)
    │
    ▼
model.py → Vision Transformer
    │
    ▼
train.py → Training Loop
    │
    ▼
checkpoints/ → Saved Model
```

### 2. ACTIVE LEARNING PIPELINE
```
Unlabeled Images (dataset/unlabeled/)
    │
    ▼
model.py → Extract Attention Maps
    │
    ▼
active_learning.py → Compute Uncertainty (Entropy)
    │
    ▼
active_learning.py → Rank & Select Top-K
    │
    ▼
selected_for_labeling/ → Human Labeling
    │
    ▼
dataset/defect or dataset/normal → Re-train
```

### 3. INFERENCE PIPELINE
```
New Image (Camera/Upload)
    │
    ▼
inference.py → Preprocess (resize, normalize)
    │
    ▼
model.py → ViT Forward Pass
    │
    ▼
inference.py → Predict (Defect/Normal)
    │
    ▼
arduino_comm.py → Send Command
    │
    ▼
Arduino Servo → Physical Sorting
```

---

## 🧠 Model Architecture

### Vision Transformer (ViT)
```
Input Image (224×224×3)
    │
    ▼
Patch Embedding (16×16 patches)
    │
    ▼
Transformer Encoder (12 layers)
    │  ┌─────────────────────┐
    │  │ Multi-Head          │
    │  │ Self-Attention      │ ──▶ Attention Maps
    │  │                     │     (for Active Learning)
    │  └─────────────────────┘
    │
    ▼
[CLS] Token Representation
    │
    ▼
Classification Head
    │
    ▼
Output: [Defect Prob, Normal Prob]
```

---

## 🔄 Active Learning Loop

```
┌──────────────────────────────────────────────┐
│  ITERATION 0: Initial Model                  │
│  - Train on labeled data (defect + normal)   │
└──────────────────┬───────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────┐
│  ITERATION N:                                │
│  1. Load unlabeled images                    │
│  2. Extract attention maps from ViT          │
│  3. Compute attention entropy (uncertainty)  │
│  4. Rank samples by entropy (high = unsure)  │
│  5. Select Top-K most uncertain              │
│  6. Human labels selected samples            │
│  7. Add to training set                      │
│  8. Re-train model                           │
│  9. Repeat                                   │
└──────────────────┬───────────────────────────┘
                   │
                   ▼
              [Loop continues]
```

### Uncertainty Metrics
- **Attention Entropy:** H(A) = -Σ(a_i * log(a_i))
  - High entropy = model uncertain where to look
- **Prediction Entropy:** H(P) = -Σ(p_i * log(p_i))
  - High entropy = model uncertain about class
- **Combined:** 0.6 * H(A) + 0.4 * H(P)

---

## 🤖 Hardware Integration

### Arduino Sorting System
```
┌─────────────────────────────────────────────┐
│           Python (inference.py)             │
│  Prediction: DEFECT or NORMAL               │
└──────────────────┬──────────────────────────┘
                   │
                   │ USB Serial (9600 baud)
                   │
                   ▼
┌─────────────────────────────────────────────┐
│        Arduino (arduino_servo.ino)          │
│  - Receives command: "DEFECT" or "NORMAL"   │
│  - Controls servo motor                     │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
            ┌──────────────┐
            │ Servo Motor  │
            │   Pin 9      │
            └──────┬───────┘
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
   ┌─────────┐          ┌─────────┐
   │ Defect  │          │ Normal  │
   │  Bin    │          │  Path   │
   │  (0°)   │          │ (180°)  │
   └─────────┘          └─────────┘
```

### Servo Positions
- **0°** → Defect Bin (left)
- **90°** → Neutral (center)
- **180°** → Normal Path (right)

---

## 📁 File Responsibilities

### Core Modules

| File | Purpose | Key Functions |
|------|---------|---------------|
| `model.py` | ViT model definition | `forward()`, `extract_attention_maps()`, `get_prediction()` |
| `data_loader.py` | Dataset handling | `IndustrialDefectDataset`, `create_dataloaders()` |
| `train.py` | Model training | `Trainer.train()`, `train_epoch()`, `validate()` |
| `active_learning.py` | Active learning | `compute_uncertainty_scores()`, `select_samples_for_labeling()` |
| `inference.py` | Real-time inference | `InferenceEngine.predict()`, `preprocess_image()` |
| `arduino_comm.py` | Arduino control | `ArduinoController.sort_defect()`, `sort_normal()` |
| `app.py` | Web dashboard | Flask routes, API endpoints |

### Supporting Files

| File | Purpose |
|------|---------|
| `system_integration.py` | End-to-end workflow demo |
| `start.py` | Quick start launcher |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `QUICKSTART.md` | Quick start guide |

---

## 🎯 Workflow Summary

### Development Phase (Current - 30%)
1. ✅ Code structure complete
2. ✅ Dataset handling ready
3. ✅ Model architecture defined
4. ✅ Active learning implemented
5. ✅ Dashboard created
6. ⏳ Waiting for dataset
7. ⏳ Waiting for training

### Deployment Phase (Next - 70%)
1. Collect industrial images
2. Label initial dataset
3. Train initial model
4. Run active learning iterations
5. Deploy on hardware
6. Test in production
7. Optimize and refine

---

## 💡 Key Technologies

### Deep Learning
- **PyTorch** - Deep learning framework
- **Transformers** - HuggingFace Vision Transformer
- **torchvision** - Image preprocessing

### Web Development
- **Flask** - Web framework
- **HTML/CSS** - Dashboard UI
- **JavaScript** - Real-time updates

### Hardware
- **PySerial** - Arduino communication
- **Arduino** - Servo control
- **Servo Motor** - Physical sorting

### Data Science
- **NumPy** - Numerical operations
- **PIL** - Image processing
- **tqdm** - Progress bars

---

## 📈 Performance Considerations

### Model
- **Input:** 224×224×3 RGB images
- **Parameters:** ~86M (ViT-Base)
- **Inference Time:** ~50-100ms per image
- **Memory:** ~2GB GPU recommended

### Dataset
- **Min Size:** 100+ images per class
- **Recommended:** 500+ images per class
- **Unlabeled:** Any amount for active learning
- **Augmentation:** Rotation, flip, color jitter

### Active Learning
- **Selection:** Top 10-100 samples per iteration
- **Iterations:** 5-10 typical
- **Improvement:** 5-10% accuracy gain expected

---

## 🔧 Configuration Points

### Train Config (`train.py`)
```python
config = {
    'batch_size': 16,          # Images per batch
    'learning_rate': 1e-4,     # Optimizer LR
    'num_epochs': 50,          # Training epochs
    'pretrained': True         # Use pretrained ViT
}
```

### Active Learning Config (`active_learning.py`)
```python
al_config = {
    'k': 100,                  # Samples to select
    'method': 'attention_entropy',
    'strategy': 'top_k'        # Selection strategy
}
```

### Inference Config (`inference.py`)
```python
inference_config = {
    'threshold': 0.5,          # Decision threshold
    'device': 'cuda'           # GPU or CPU
}
```

---

## 🎓 Academic Value

This project demonstrates:
1. **Computer Vision** - Image classification
2. **Deep Learning** - Transformer architecture
3. **Active Learning** - Intelligent data selection
4. **Attention Mechanisms** - Uncertainty estimation
5. **IoT Integration** - Hardware control
6. **Web Development** - Real-time monitoring
7. **System Design** - End-to-end pipeline

Perfect for:
- Final year project
- Research demonstration
- Industry showcase
- Technical portfolio

---

**Ready to start? Run:** `python start.py`
