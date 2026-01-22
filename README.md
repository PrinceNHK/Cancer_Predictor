# 🔬 Automated Colon Cancer Classification using CNN and Flask

A complete end-to-end deep learning project for automated histopathological colon image classification with real-time predictions and Grad-CAM visualization.

---

## 📋 Project Overview

This system uses a **Convolutional Neural Network (CNN)** to classify colon tissue images into two categories:

- **Normal**: Healthy colon tissue
- **Malignant (Adenocarcinoma)**: Cancerous tissue

The Flask web application provides an intuitive interface for uploading images and receiving real-time predictions with confidence scores and Grad-CAM visualization.

---

## ✨ Key Features

- ✅ Advanced CNN Architecture (4 convolutional blocks)
- ✅ Real-time Image Predictions
- ✅ Grad-CAM Visual Explanations
- ✅ Modern Web Interface
- ✅ Model Evaluation Metrics
- ✅ Error Handling & Validation
- ✅ Data Augmentation for Training

---

## ⚡ Quick Start (5 Easy Steps)

### **Step 1: Setup Project**
```bash
cd colon-cancer-classification
python -m venv venv
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 3: Download Dataset**

**Dataset Source**: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images

**Instructions**:
1. Visit the Kaggle link above
2. Click **Download** button (requires free Kaggle account)
3. Extract the downloaded `lung_colon_image_set.zip`
4. Copy the `lung_colon_image_set/` folder to your project root

**Expected folder structure**:
```
colon-cancer-classification/
├── lung_colon_image_set/
│   └── colon_image_sets/
│       ├── colon_n/          (Normal images - 5000)
│       └── colon_aca/        (Malignant images - 5000)
└── [other project files]
```

### **Step 4: Train the Model**
```bash
python train_model.py
```

This will:
- Load images from `lung_colon_image_set/`
- Train CNN model
- Save model as `model/colon_cancer_cnn.h5`
- Generate evaluation plots
- Expected training time: 10-30 minutes

### **Step 5: Run Web Application**
```bash
python app.py
```

Open your browser: **http://localhost:5000**

---

## 📦 Project Structure

```
colon-cancer-classification/
│
├── lung_colon_image_set/          ⬅️ DATASET (Download from Kaggle)
│   └── colon_image_sets/
│       ├── colon_n/               (Normal - 5000 images)
│       └── colon_aca/             (Malignant - 5000 images)
│
├── model/
│   └── colon_cancer_cnn.h5        (Trained model file)
│
├── static/
│   ├── uploads/                   (Uploaded images)
│   └── gradcam/                   (Grad-CAM visualizations)
│
├── templates/
│   ├── index.html                 (Home page)
│   ├── upload.html                (Upload interface)
│   └── result.html                (Results display)
│
├── app.py                         (Flask web server)
├── train_model.py                 (Model training script)
├── gradcam.py                     (Grad-CAM utility)
├── config.py                      (Configuration)
├── requirements.txt               (Python dependencies)
└── README.md                      (This file)
```

---

## 🚀 How to Use the Application

### **Home Page** (`/`)
- Project overview and information
- Features and capabilities

### **Upload Page** (`/upload`)
- Drag & drop image or click to select
- Supported formats: PNG, JPG, JPEG
- Maximum file size: 16MB

### **Results Page** (`/result`)
- Prediction: Normal or Malignant
- Confidence Score (%)
- Probability breakdown
- Grad-CAM visualization showing important regions

---

## 🎓 Training Details

### Model Architecture
```
Input (224x224x3)
    ↓
Conv Block 1: 32 filters → Batch Norm → MaxPool → Dropout
Conv Block 2: 64 filters → Batch Norm → MaxPool → Dropout
Conv Block 3: 128 filters → Batch Norm → MaxPool → Dropout
Conv Block 4: 256 filters → Batch Norm → MaxPool → Dropout
    ↓
Global Average Pooling
    ↓
Dense(512) → Batch Norm → Dropout
Dense(256) → Batch Norm → Dropout
    ↓
Output: Dense(2, softmax) → [Normal, Malignant]
```

### Expected Performance
- Accuracy: 94-97%
- Precision: 95-98%
- Recall: 92-96%
- F1-Score: 93-97%

---

## 🔍 Grad-CAM Visualization

**Grad-CAM** shows which regions of the image the CNN focuses on when making predictions:

- 🔴 **Red/Orange regions**: High importance (strong influence)
- 🔵 **Blue regions**: Low importance (weak influence)

This helps verify the model is using relevant pathological features for classification.

---

## 🐛 Troubleshooting

### ❌ Model not found
**Solution**: Run `python train_model.py` first to train the model

### ❌ Out of memory (OOM)
**Solution**: Reduce batch size in `train_model.py`:
```python
BATCH_SIZE = 16  # Default is 32
```

### ❌ Flask port already in use
**Solution**: Change port in `app.py`:
```python
app.run(port=5001)
```

### ❌ Dataset not found
**Solution**: 
1. Download from: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images
2. Extract to project root as `lung_colon_image_set/`

### ❌ Slow predictions
**Solution**: Update TensorFlow:
```bash
pip install --upgrade tensorflow
```

---

## 📊 Dataset Information

**Source**: Kaggle - Lung and Colon Cancer Histopathological Images

**Link**: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images

**Dataset Details**:
- **Total Images**: 25,000 histopathological slides
- **Image Size**: Typically 768×768 pixels
- **Colon Images**: 10,000 images
  - Normal (colon_n): 5,000
  - Adenocarcinoma (colon_aca): 5,000
- **Lung Images**: 15,000 images (not used in this project)
- **Format**: PNG images

---

## 💻 VS Code Setup

### 1. Open Project
```bash
code colon-cancer-classification
```

### 2. Select Python Interpreter
- Press `Ctrl+Shift+P`
- Type: "Python: Select Interpreter"
- Choose: `./venv/Scripts/python`

### 3. Run Training
- Open `train_model.py`
- Right-click → "Run Python File in Terminal"

### 4. Run Web App
- Open `app.py`
- Right-click → "Run Python File in Terminal"
- Open: http://localhost:5000

---

## 📚 Technologies Used

- **Deep Learning**: TensorFlow/Keras
- **Image Processing**: OpenCV, NumPy
- **Web Framework**: Flask
- **Visualization**: Matplotlib
- **Metrics**: scikit-learn

---

## ⚠️ Important Disclaimer

**This system is for RESEARCH AND EDUCATIONAL PURPOSES ONLY**

- ❌ NOT approved for clinical diagnosis
- ❌ MUST be reviewed by medical professionals
- ❌ NEVER use as sole basis for medical decisions
- ✅ Always consult qualified pathologists/oncologists

---

## 📄 License

This project is provided as-is for educational purposes.

---

## 👨‍💻 Project Demonstrates

- Deep Learning with Convolutional Neural Networks
- Medical Image Analysis
- Full-stack Web Application Development
- Model Interpretability (Grad-CAM)
- Data Preprocessing and Augmentation

---

## 📞 Support & Help

If you encounter issues:
1. Check the **Troubleshooting** section above
2. Verify dataset is properly placed in project root
3. Ensure all dependencies are installed: `pip install -r requirements.txt`
4. Check model file exists: `model/colon_cancer_cnn.h5`
5. Review TensorFlow documentation: https://www.tensorflow.org

---

## 🎯 Next Steps

1. ✅ Download and place dataset
2. ✅ Train the model
3. ✅ Run web application
4. ✅ Test with sample images
5. ✅ Fine-tune hyperparameters
6. ✅ Deploy to production

---

**🚀 Happy Deep Learning!**
