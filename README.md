# 🔬 Automated Colon Cancer Classification using CNN and Flask

A complete end-to-end deep learning project for automated histopathological colon image classification with real-time predictions and Grad-CAM visualization.

## 📋 Project Overview

This system uses a Convolutional Neural Network (CNN) to classify colon tissue images into:
- **Normal**: Healthy colon tissue
- **Malignant (Adenocarcinoma)**: Cancerous tissue

The Flask web application provides an intuitive interface for uploading images and receiving real-time predictions with:
- Confidence scores
- Class probability breakdown
- Grad-CAM heatmap visualization showing which regions influenced the prediction

## ✨ Key Features

- **Advanced CNN Architecture**: 4 convolutional blocks with batch normalization and dropout
- **Data Augmentation**: Rotation, flipping, zoom, shear for robust training
- **Grad-CAM Visualization**: Visual explanation of model predictions
- **Real-time Predictions**: Sub-second inference on GPU/CPU
- **Modern Web Interface**: Clean, responsive HTML/CSS/JavaScript
- **Model Evaluation**: Accuracy, Precision, Recall, F1-score, Confusion Matrix
- **Production Ready**: Error handling, input validation, logging

## ⚡ Quick Start (5 Steps)

### Step 1: Clone and Setup
```bash
# Navigate to the project directory
cd colon-cancer-classification

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download Dataset
1. Go to: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images
2. Download and extract `lung_colon_image_set.zip`
3. Place `lung_colon_image_set/` folder in project root

### Step 4: Train Model
```bash
python train_model.py
```
This creates `model/colon_cancer_cnn.h5`

### Step 5: Run Web Application
```bash
python app.py
```
Open browser: http://localhost:5000

## ✨ Key Features

- **Advanced CNN Architecture**: 4 convolutional blocks with batch normalization and dropout
- **Data Augmentation**: Rotation, flipping, zoom, shear for robust training
- **Grad-CAM Visualization**: Visual explanation of model predictions
- **Real-time Predictions**: Sub-second inference on GPU/CPU
- **Modern Web Interface**: Clean, responsive HTML/CSS/JavaScript
- **Model Evaluation**: Accuracy, Precision, Recall, F1-score, Confusion Matrix
- **Production Ready**: Error handling, input validation, logging

## 📦 Project Structure

```
colon-cancer-classification/
├── lung_colon_image_set/              # Dataset (download from Kaggle)
│   └── colon_image_sets/
│       ├── colon_n/                   # Normal images (5000)
│       └── colon_aca/                 # Adenocarcinoma (5000)
├── model/
│   └── colon_cancer_cnn.h5            # Trained model (generated after training)
├── static/
│   ├── uploads/                       # Uploaded images (auto-created)
│   └── gradcam/                       # Grad-CAM visualizations (auto-created)
├── templates/
│   ├── index.html                     # Home page
│   ├── upload.html                    # Image upload page
│   └── result.html                    # Prediction results page
├── app.py                             # Flask web application
├── train_model.py                     # Model training script
├── gradcam.py                         # Grad-CAM visualization utility
├── config.py                          # Configuration settings
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
└── setup.bat                          # Setup script for Windows
```

## 🚀 Getting Started

### 1. Prerequisites

- **Python 3.8 or higher**
- **VS Code** (recommended)
- **Git** (optional)

### 2. Installation

#### Step 1: Create Project Directory

```bash
# Navigate to desired location
cd C:\Users\haris\OneDrive\Desktop

# Project is already created at:
# colon-cancer-classification/
cd colon-cancer-classification
```

#### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- TensorFlow/Keras (deep learning)
- OpenCV (image processing)
- NumPy & Pandas (data handling)
- Matplotlib (visualization)
- Flask (web framework)
- scikit-learn (metrics & evaluation)

### 3. Dataset Setup

#### Download Dataset

The project uses the **Lung and Colon Cancer Histopathological Images** dataset from Kaggle.

**Dataset Link**: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images

**Steps to Download**:

1. Visit: https://www.kaggle.com/datasets/andrewmvd/lung-and-colon-cancer-histopathological-images
2. Click "Download" button (requires Kaggle account)
3. Extract the downloaded file
4. Place the `lung_colon_image_set/` folder in your project root

#### Expected Dataset Structure

```
colon-cancer-classification/
└── lung_colon_image_set/
    └── colon_image_sets/
        ├── colon_n/              # Normal images (5000 images)
        └── colon_aca/            # Adenocarcinoma (5000 images)
```

#### Configure Dataset Path

The default dataset path in `train_model.py` is:
```python
DATASET_PATH = r"lung_colon_image_set\colon_image_sets"
```

If your dataset is in a different location, update `DATASET_PATH` in `train_model.py`:

```python
# Example for Windows:
DATASET_PATH = r"C:\path\to\lung_colon_image_set\colon_image_sets"

# Example for Linux/Mac:
DATASET_PATH = "/path/to/lung_colon_image_set/colon_image_sets"
```

**Note**: The dataset is NOT included in this repository. You must download it separately from Kaggle.

## 🎓 Training the Model

### Step 1: Run Training Script

```bash
python train_model.py
```

This will:
1. Load and preprocess images from the dataset
2. Split data into training (60%), validation (20%), and test (20%)
3. Build the CNN model
4. Train for up to 50 epochs with early stopping
5. Evaluate on test set
6. Save model as `model/colon_cancer_cnn.h5`
7. Generate `confusion_matrix.png` and `training_history.png`

### Expected Output

```
============================================================
LOADING DATASET
============================================================
Loading class: colon_n (Label: 0)
Loaded 5000 images from colon_n

Loading class: colon_aca (Label: 1)
Loaded 5000 images from colon_aca

Dataset shape: (10000, 224, 224, 3)
============================================================
BUILDING CNN MODEL
============================================================
Model: "sequential"
...
============================================================
TRAINING MODEL
============================================================
Training set size: 4800
Validation set size: 1200
Test set size: 2000
Epoch 1/50
...
✓ Model saved to model/colon_cancer_cnn.h5
```

### Training Performance

Typical performance metrics (varies with dataset):
- **Accuracy**: 94-97%
- **Precision**: 95-98%
- **Recall**: 92-96%
- **F1-Score**: 93-97%

## 🌐 Running the Web Application

### Step 1: Start Flask Server

```bash
python app.py
```

You should see:

```
============================================================
STARTING FLASK APPLICATION
============================================================
✓ Model loaded successfully

Starting Flask server...
Open browser and go to: http://localhost:5000
============================================================
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

### Step 2: Open Web Browser

Open your browser and navigate to:
```
http://localhost:5000
```

### Step 3: Use the Application

1. **Home Page** (`/`): Overview and project information
2. **Upload Page** (`/upload`): Upload image for analysis
   - Drag & drop or click to select image
   - Supports PNG, JPG, JPEG
   - Max file size: 16MB
3. **Results Page** (`/result`): View predictions and Grad-CAM visualization

## 📊 Model Architecture

```
Input: 224x224x3 Image
    ↓
Block 1: Conv2D(32) → BN → Conv2D(32) → BN → MaxPool → Dropout(0.25)
Block 2: Conv2D(64) → BN → Conv2D(64) → BN → MaxPool → Dropout(0.25)
Block 3: Conv2D(128) → BN → Conv2D(128) → BN → MaxPool → Dropout(0.25)
Block 4: Conv2D(256) → BN → Conv2D(256) → BN → MaxPool → Dropout(0.25)
    ↓
Global Average Pooling
    ↓
Dense(512) → BN → Dropout(0.5)
Dense(256) → BN → Dropout(0.5)
    ↓
Output: Dense(2, softmax) → [Normal, Malignant]
```

**Total Parameters**: ~2.5M

## 🔍 Grad-CAM Visualization

**Grad-CAM** (Gradient-weighted Class Activation Mapping) visualizes which regions of the image the CNN focuses on when making predictions.

- **Red/Orange regions**: High importance (strong influence on prediction)
- **Blue regions**: Low importance (weak influence on prediction)

This helps verify that the model is making decisions based on relevant pathological features.

### How it Works

1. Compute gradients of predicted class with respect to feature maps
2. Weight feature maps by average gradients (class activation map)
3. Overlay on original image with transparency

## 💻 Using in VS Code

### 1. Open Project Folder

```bash
# Open VS Code
code colon-cancer-classification
```

Or use File → Open Folder

### 2. Configure Python Interpreter

1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type: "Python: Select Interpreter"
3. Choose the virtual environment: `./venv/Scripts/python`

### 3. Run Training

1. Open `train_model.py`
2. Right-click → "Run Python File in Terminal"
   Or press `Ctrl+F5`

### 4. Run Flask App

1. Open `app.py`
2. Right-click → "Run Python File in Terminal"
3. Click on link in terminal or open `http://localhost:5000`

### 5. Debug

- Set breakpoints by clicking on line numbers
- Run with Debug (F5) for step-through debugging
- Use Debug Console to inspect variables

## 🧪 Testing

### Test with Sample Image

```python
# test_model.py
import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load model
model = load_model('model/colon_cancer_cnn.h5')

# Load test image
image = cv2.imread('path/to/image.jpg')
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
image = cv2.resize(image, (224, 224)) / 255.0
image = np.expand_dims(image, axis=0)

# Predict
prediction = model.predict(image)
class_idx = np.argmax(prediction[0])
confidence = prediction[0][class_idx]

classes = ['Normal', 'Malignant (Adenocarcinoma)']
print(f"Class: {classes[class_idx]}")
print(f"Confidence: {confidence * 100:.2f}%")
```

## 📈 Performance Optimization

### GPU Acceleration

To use GPU (if available):

```python
# Automatically detected by TensorFlow
# Ensure CUDA and cuDNN are installed
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))
```

### Batch Processing

```python
# Process multiple images
images = [...]  # List of preprocessed images
predictions = model.predict(np.array(images), batch_size=32)
```

## 🐛 Troubleshooting

### Issue: Model not found

**Solution**: Run `python train_model.py` first to train and save the model.

### Issue: Out of memory (OOM)

**Solution**: Reduce batch size in `train_model.py`:
```python
BATCH_SIZE = 16  # Default is 32
```

### Issue: Flask port already in use

**Solution**: Use different port:
```python
app.run(port=5001)  # Or any available port
```

### Issue: Slow predictions

**Solution**: Ensure you're on the latest TensorFlow version:
```bash
pip install --upgrade tensorflow
```

### Issue: CUDA not detected

**Solution**: Install CPU version if GPU unavailable:
```bash
pip uninstall tensorflow
pip install tensorflow
```

## 📝 Key Files Explanation

### `train_model.py`
- Loads dataset from folder structure
- Implements CNN architecture
- Handles data augmentation
- Trains model with early stopping
- Evaluates and saves model
- Generates evaluation plots

### `app.py`
- Flask web server
- Image upload endpoint
- Prediction API endpoint
- Grad-CAM generation
- Error handling and validation

### `gradcam.py`
- Grad-CAM implementation
- Heatmap generation
- Image overlay functionality
- Base64 encoding for web display

### `templates/`
- `index.html`: Home page with project info
- `upload.html`: Image upload interface
- `result.html`: Results display with visualization

## 📚 References

- **TensorFlow/Keras**: https://www.tensorflow.org
- **OpenCV**: https://opencv.org
- **Grad-CAM**: "Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization"
- **CNN**: Deep Learning textbook by Goodfellow, Bengio, Courville

## ⚠️ Important Disclaimer

**This AI system is for RESEARCH AND EDUCATIONAL PURPOSES ONLY.**

- **NOT** approved for clinical diagnosis
- **MUST** be reviewed by qualified medical professionals
- **NEVER** use as sole basis for medical decisions
- Always consult with pathologists/oncologists

## 📄 License

This project is provided as-is for educational purposes.

## 👨‍💻 Authors

Created as a comprehensive AI/ML education project demonstrating:
- Deep Learning with CNNs
- Medical Image Analysis
- Full-stack Web Development
- Model Interpretability (Grad-CAM)

## 📞 Support

For issues or questions:
1. Check Troubleshooting section above
2. Review code comments
3. Consult TensorFlow documentation
4. Check file paths and dataset structure

## 🎯 Next Steps

1. Train the model with your dataset
2. Evaluate performance
3. Deploy to production if needed
4. Fine-tune hyperparameters for better accuracy
5. Collect more training data
6. Implement additional visualization techniques

---

**Happy Deep Learning! 🚀**
#   C a n c e r _ P r e d i c t o r 
 
 