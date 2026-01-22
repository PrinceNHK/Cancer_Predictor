"""
Configuration file for Colon Cancer Classification project
Centralized settings for easy customization
"""

# ==================== Paths ====================
DATASET_PATH = r"C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets"
MODEL_PATH = "model/colon_cancer_cnn.h5"
UPLOAD_FOLDER = "static/uploads"
GRADCAM_FOLDER = "static/gradcam"

# ==================== Model Configuration ====================
IMG_SIZE = 224  # Image size for model
NUM_CLASSES = 2  # Normal, Malignant
CLASS_NAMES = ['Normal', 'Malignant (Adenocarcinoma)']

# ==================== Training Configuration ====================
BATCH_SIZE = 32  # Reduce to 16 if running out of memory
EPOCHS = 50
VALIDATION_SPLIT = 0.2
TEST_SPLIT = 0.2
RANDOM_SEED = 42
LEARNING_RATE = 0.001

# ==================== Data Augmentation ====================
AUGMENTATION_CONFIG = {
    'rotation_range': 20,
    'width_shift_range': 0.2,
    'height_shift_range': 0.2,
    'horizontal_flip': True,
    'vertical_flip': True,
    'zoom_range': 0.2,
    'shear_range': 0.15,
}

# ==================== Flask Configuration ====================
FLASK_DEBUG = True
FLASK_HOST = '0.0.0.0'
FLASK_PORT = 5000
MAX_UPLOAD_SIZE = 16 * 1024 * 1024  # 16 MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# ==================== Model Training Callbacks ====================
EARLY_STOPPING_PATIENCE = 10
EARLY_STOPPING_MONITOR = 'val_loss'

REDUCE_LR_PATIENCE = 5
REDUCE_LR_FACTOR = 0.5
REDUCE_LR_MIN = 0.00001

# ==================== Grad-CAM Configuration ====================
GRADCAM_LAYER = 'conv2d_11'  # Last convolutional layer (adjust if model changes)
GRADCAM_ALPHA = 0.4  # Heatmap transparency

# ==================== UI Configuration ====================
RESULTS_TIMEOUT = 30  # Seconds to keep session data
CONFIDENCE_THRESHOLD = 0.5  # Minimum confidence for confident predictions

# ==================== Logging ====================
LOG_LEVEL = 'INFO'
LOG_FILE = 'app.log'

# ==================== Ensemble Parameters ====================
USE_GPU = True  # Set to False for CPU only
USE_MIXED_PRECISION = False  # For faster training on GPU

if __name__ == "__main__":
    print("Configuration file loaded")
    print(f"Dataset: {DATASET_PATH}")
    print(f"Model: {MODEL_PATH}")
    print(f"Classes: {CLASS_NAMES}")
    print(f"Image Size: {IMG_SIZE}x{IMG_SIZE}")
    print(f"Batch Size: {BATCH_SIZE}")
    print(f"Epochs: {EPOCHS}")
