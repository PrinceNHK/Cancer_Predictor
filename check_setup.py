"""
Simple test script to verify model and dependencies
Run this to check if everything is set up correctly
"""

import sys
import importlib

def check_library(name, import_name=None):
    """Check if library is installed"""
    if import_name is None:
        import_name = name
    
    try:
        module = importlib.import_module(import_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"✓ {name:20} {version}")
        return True
    except ImportError:
        print(f"✗ {name:20} NOT INSTALLED")
        return False


def check_model():
    """Check if model file exists"""
    import os
    model_path = 'model/colon_cancer_cnn.h5'
    
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"✓ Model file found ({size_mb:.2f} MB)")
        return True
    else:
        print(f"✗ Model file NOT found at {model_path}")
        print(f"  Run: python train_model.py")
        return False


def check_dataset():
    """Check if dataset exists"""
    import os
    
    dataset_path = r"C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets"
    
    if os.path.exists(dataset_path):
        classes = os.listdir(dataset_path)
        print(f"✓ Dataset found with classes: {classes}")
        
        for cls in classes:
            cls_path = os.path.join(dataset_path, cls)
            if os.path.isdir(cls_path):
                img_count = len([f for f in os.listdir(cls_path) if f.endswith(('.png', '.jpg', '.jpeg'))])
                print(f"  - {cls}: {img_count} images")
        
        return True
    else:
        print(f"✗ Dataset NOT found at {dataset_path}")
        return False


def main():
    """Run all checks"""
    print("=" * 60)
    print("ENVIRONMENT CHECK")
    print("=" * 60)
    
    print(f"\nPython Version: {sys.version}")
    print(f"Python Path: {sys.executable}")
    
    print("\n" + "=" * 60)
    print("CHECKING LIBRARIES")
    print("=" * 60)
    
    libraries = [
        ("TensorFlow", "tensorflow"),
        ("Keras", "keras"),
        ("NumPy", "numpy"),
        ("Pandas", "pandas"),
        ("OpenCV", "cv2"),
        ("Matplotlib", "matplotlib"),
        ("Scikit-learn", "sklearn"),
        ("Flask", "flask"),
        ("Pillow", "PIL"),
    ]
    
    all_installed = True
    for name, import_name in libraries:
        if not check_library(name, import_name):
            all_installed = False
    
    print("\n" + "=" * 60)
    print("CHECKING FILES")
    print("=" * 60)
    
    print("\nModel:")
    has_model = check_model()
    
    print("\nDataset:")
    has_dataset = check_dataset()
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if all_installed and has_model and has_dataset:
        print("✓ Everything is ready! Run: python app.py")
    else:
        print("\n⚠️  Issues found:")
        if not all_installed:
            print("  1. Install missing libraries: pip install -r requirements.txt")
        if not has_model:
            print("  2. Train model: python train_model.py")
        if not has_dataset:
            print("  3. Check dataset location in train_model.py")
    
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
