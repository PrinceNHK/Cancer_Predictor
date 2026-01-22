# 🚀 Quick Start Guide

## 5-Minute Setup

### 1. Open Terminal in VS Code
- Press `Ctrl + ~` (backtick) to open integrated terminal
- Or use Terminal → New Terminal

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Train Model
```bash
python train_model.py
```

⏱️ **Training Time**: 30-60 minutes (depends on dataset size and GPU)

Monitor the output:
- Loading dataset ✓
- Building model ✓
- Training epochs 1/50
- Final evaluation metrics
- Model saved ✓

### 5. Run Flask App
```bash
python app.py
```

### 6. Open Browser
Visit: **http://localhost:5000**

## 🎯 First Prediction

1. Click "Start Analysis"
2. Upload a colon tissue image (PNG/JPG)
3. Wait for analysis (3-5 seconds)
4. View results with Grad-CAM visualization

## 📊 Expected Results

- **Accuracy**: 94-97%
- **Prediction time**: < 1 second
- **Grad-CAM**: Shows important regions in red/orange

## ⚙️ File Locations

- **Dataset**: `C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets`
- **Model**: `colon-cancer-classification\model\colon_cancer_cnn.h5` (created after training)
- **Web uploads**: `colon-cancer-classification\static\uploads\`

## 🆘 Issues?

### "Model not found"
→ Run `python train_model.py` first

### "No images found"
→ Check dataset path in `train_model.py` line 20

### "Port already in use"
→ Change port in `app.py` line 305: `app.run(port=5001)`

### "Out of memory"
→ Reduce `BATCH_SIZE` in `train_model.py` line 18

---

**You're ready to go! Happy analyzing! 🔬**
