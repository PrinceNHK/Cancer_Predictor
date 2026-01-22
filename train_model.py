"""
Colon Cancer Classification - Model Training Script
Trains a CNN model on histopathological colon images
"""

import os
import numpy as np
import pandas as pd
import cv2
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score, classification_report

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

# ==================== Configuration ====================
DATASET_PATH = r"C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets"
MODEL_SAVE_PATH = "model/colon_cancer_cnn.h5"
IMG_SIZE = 224  # Optimized for CPU
BATCH_SIZE = 16  # Reduced for CPU (was 32) - faster training
EPOCHS = 20     # Reduced for faster training (was 50)
RANDOM_SEED = 42

# Set random seeds for reproducibility
np.random.seed(RANDOM_SEED)
tf.random.set_seed(RANDOM_SEED)

# CPU Optimization for Iris Xe - enable threading
tf.config.threading.set_intra_op_parallelism_threads(4)
tf.config.threading.set_inter_op_parallelism_threads(4)

# ==================== Data Loading ====================
def load_dataset(dataset_path, img_size=224):
    """
    Load images and labels from dataset directory
    
    Args:
        dataset_path: Path to dataset with class folders (colon_n, colon_aca)
        img_size: Target image size (224x224)
    
    Returns:
        X: Array of images
        y: Array of labels (0: Normal, 1: Malignant)
        class_names: List of class names
    """
    print("=" * 60)
    print("LOADING DATASET")
    print("=" * 60)
    
    images = []
    labels = []
    class_names = []
    class_dict = {}
    
    # Get class folders
    classes = sorted(os.listdir(dataset_path))
    
    for idx, class_name in enumerate(classes):
        class_path = os.path.join(dataset_path, class_name)
        
        if not os.path.isdir(class_path):
            continue
        
        class_dict[class_name] = idx
        class_names.append(class_name)
        
        print(f"\nLoading class: {class_name} (Label: {idx})")
        
        image_count = 0
        for image_file in os.listdir(class_path):
            if image_file.endswith(('.png', '.jpg', '.jpeg')):
                image_path = os.path.join(class_path, image_file)
                
                try:
                    # Read and preprocess image
                    image = cv2.imread(image_path)
                    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                    image = cv2.resize(image, (img_size, img_size))
                    image = image / 255.0  # Normalize to [0, 1]
                    
                    images.append(image)
                    labels.append(idx)
                    image_count += 1
                except Exception as e:
                    print(f"Error loading {image_path}: {e}")
        
        print(f"Loaded {image_count} images from {class_name}")
    
    X = np.array(images, dtype=np.float32)
    y = np.array(labels, dtype=np.int32)
    
    print(f"\nDataset shape: {X.shape}")
    print(f"Labels shape: {y.shape}")
    print(f"Number of classes: {len(class_names)}")
    print(f"Class names: {class_names}")
    
    return X, y, class_names, class_dict


# ==================== Build CNN Model ====================
def build_model(num_classes=2):
    """
    Build CNN model for image classification
    
    Args:
        num_classes: Number of output classes
    
    Returns:
        Compiled Keras model
    """
    print("\n" + "=" * 60)
    print("BUILDING CNN MODEL")
    print("=" * 60)
    
    model = models.Sequential([
        # Block 1 - Optimized for CPU (reduced filters)
        layers.Conv2D(16, (3, 3), activation='relu', padding='same', input_shape=(224, 224, 3)),
        layers.BatchNormalization(),
        layers.Conv2D(16, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Block 2
        layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Block 3
        layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Global Average Pooling
        layers.GlobalAveragePooling2D(),
        
        # Fully Connected Layers - Reduced for CPU
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        
        layers.Dense(128, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        
        # Output Layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    # Compile model
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    model.summary()
    return model


# ==================== Data Augmentation ====================
def get_data_augmentation():
    """
    Create data augmentation pipeline
    
    Returns:
        ImageDataGenerator instance
    """
    return ImageDataGenerator(
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        vertical_flip=True,
        zoom_range=0.2,
        shear_range=0.15,
        fill_mode='nearest'
    )


# ==================== Train Model ====================
def train_model(X, y, model, class_names):
    """
    Train the CNN model
    
    Args:
        X: Training images
        y: Training labels
        model: Keras model
        class_names: List of class names
    """
    print("\n" + "=" * 60)
    print("TRAINING MODEL")
    print("=" * 60)
    
    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_SEED, stratify=y
    )
    
    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train, test_size=0.2, random_state=RANDOM_SEED, stratify=y_train
    )
    
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Validation set size: {X_val.shape[0]}")
    print(f"Test set size: {X_test.shape[0]}")
    
    # Data augmentation
    datagen = get_data_augmentation()
    
    # Callbacks
    early_stopping = EarlyStopping(
        monitor='val_loss',
        patience=4,  # Reduced patience for faster stopping on CPU
        restore_best_weights=True,
        verbose=1
    )
    
    reduce_lr = ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=2,  # Reduced patience for CPU
        min_lr=0.00001,
        verbose=1
    )
    
    # Train model
    history = model.fit(
        datagen.flow(X_train, y_train, batch_size=BATCH_SIZE),
        validation_data=(X_val, y_val),
        epochs=EPOCHS,
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )
    
    # Evaluate on test set
    print("\n" + "=" * 60)
    print("MODEL EVALUATION")
    print("=" * 60)
    
    y_pred = model.predict(X_test, verbose=0)
    y_pred_classes = np.argmax(y_pred, axis=1)
    
    accuracy = accuracy_score(y_test, y_pred_classes)
    precision = precision_score(y_test, y_pred_classes, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred_classes, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred_classes, average='weighted', zero_division=0)
    
    print(f"\nAccuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred_classes, target_names=class_names))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred_classes)
    print("\nConfusion Matrix:")
    print(cm)
    
    # Plot confusion matrix
    plt.figure(figsize=(8, 6))
    plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
    plt.title('Confusion Matrix')
    plt.colorbar()
    tick_marks = np.arange(len(class_names))
    plt.xticks(tick_marks, class_names, rotation=45)
    plt.yticks(tick_marks, class_names)
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig('confusion_matrix.png', dpi=100, bbox_inches='tight')
    print("Confusion matrix saved as 'confusion_matrix.png'")
    
    # Plot training history
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.title('Model Loss')
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()
    plt.title('Model Accuracy')
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('training_history.png', dpi=100, bbox_inches='tight')
    print("Training history saved as 'training_history.png'")
    
    return history


# ==================== Main ====================
if __name__ == "__main__":
    try:
        # Load dataset
        X, y, class_names, class_dict = load_dataset(DATASET_PATH, IMG_SIZE)
        
        if X.shape[0] == 0:
            print("ERROR: No images found in dataset!")
            exit(1)
        
        # Build model
        model = build_model(num_classes=len(class_names))
        
        # Train model
        history = train_model(X, y, model, class_names)
        
        # Save model
        os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
        model.save(MODEL_SAVE_PATH)
        print(f"\n✓ Model saved to {MODEL_SAVE_PATH}")
        
        print("\n" + "=" * 60)
        print("TRAINING COMPLETE!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
