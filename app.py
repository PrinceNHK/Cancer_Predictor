"""
Flask Web Application for Colon Cancer Classification
Real-time prediction with Grad-CAM visualization
"""

import os
import numpy as np
import cv2
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, jsonify, send_from_directory
import tensorflow as tf
from tensorflow.keras.models import load_model

from gradcam import visualize_gradcam, gradcam_to_base64

# ==================== Configuration ====================
app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['GRADCAM_FOLDER'] = 'static/gradcam'

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['GRADCAM_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# ==================== Global Variables ====================
MODEL = None
CLASS_NAMES = ['Normal', 'Malignant (Adenocarcinoma)']
IMG_SIZE = 224

# ==================== Utility Functions ====================
def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def load_trained_model():
    """Load the trained CNN model"""
    global MODEL
    try:
        model_path = 'model/colon_cancer_cnn.h5'
        if os.path.exists(model_path):
            MODEL = load_model(model_path)
            print("✓ Model loaded successfully")
            return True
        else:
            print(f"✗ Model not found at {model_path}")
            return False
    except Exception as e:
        print(f"✗ Error loading model: {e}")
        return False


def preprocess_image(image_path, target_size=224):
    """
    Preprocess image for model prediction
    
    Args:
        image_path: Path to image file
        target_size: Target image size
    
    Returns:
        img_array: Preprocessed image array (1, 224, 224, 3)
        original_img: Original image for visualization
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        original_img = img.copy()
        
        # Resize
        img = cv2.resize(img, (target_size, target_size))
        
        # Normalize
        img = img / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img, axis=0)
        
        return img_array, original_img
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None, None


def image_to_base64(image_array):
    """
    Convert image array to base64 string for HTML embedding
    
    Args:
        image_array: Image array with values in [0, 1]
    
    Returns:
        base64_string: Encoded image string
    """
    import base64
    
    # Convert to uint8
    if image_array.dtype == np.float32 or image_array.dtype == np.float64:
        image_array = (image_array * 255).astype(np.uint8)
    else:
        image_array = image_array.astype(np.uint8)
    
    # Convert RGB to BGR for cv2
    if len(image_array.shape) == 3 and image_array.shape[2] == 3:
        image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
    
    # Encode to PNG
    success, encoded_image = cv2.imencode('.png', image_array)
    
    if success:
        base64_string = base64.b64encode(encoded_image).decode()
        return f"data:image/png;base64,{base64_string}"
    
    return None


def make_prediction(img_array):
    """
    Make prediction on image
    
    Args:
        img_array: Preprocessed image array (1, 224, 224, 3)
    
    Returns:
        prediction_dict: Dictionary with prediction results
    """
    try:
        # Get prediction
        predictions = MODEL.predict(img_array, verbose=0)
        pred_class = np.argmax(predictions[0])
        confidence = float(predictions[0][pred_class])
        
        result = {
            'class': CLASS_NAMES[pred_class],
            'class_index': int(pred_class),
            'confidence': confidence,
            'all_scores': {CLASS_NAMES[i]: float(predictions[0][i]) for i in range(len(CLASS_NAMES))}
        }
        
        return result
    except Exception as e:
        print(f"Error making prediction: {e}")
        return None


# ==================== Routes ====================

@app.route('/')
def home():
    """Home page"""
    return render_template('index.html')


@app.route('/upload')
def upload_page():
    """Upload page"""
    return render_template('upload.html')


@app.route('/result')
def result():
    """Result page"""
    return render_template('result.html')


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    API endpoint for image prediction
    
    Expected: multipart/form-data with 'file' field
    Returns: JSON with prediction results
    """
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file format. Allowed: PNG, JPG, JPEG'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)
        
        # Preprocess image
        img_array, original_img = preprocess_image(upload_path, IMG_SIZE)
        
        if img_array is None:
            return jsonify({'error': 'Error processing image'}), 400
        
        # Make prediction
        prediction = make_prediction(img_array)
        
        if prediction is None:
            return jsonify({'error': 'Error making prediction'}), 400
        
        # Generate Grad-CAM
        try:
            # Find the last conv2d layer
            conv_layer_name = None
            for layer in MODEL.layers[::-1]:
                if 'conv2d' in layer.name:
                    conv_layer_name = layer.name
                    break
            
            if conv_layer_name:
                overlaid_image, heatmap = visualize_gradcam(
                    MODEL, img_array, layer_name=conv_layer_name, 
                    pred_index=prediction['class_index']
                )
                gradcam_b64 = gradcam_to_base64(overlaid_image)
            else:
                gradcam_b64 = None
        except Exception as e:
            print(f"Error generating Grad-CAM: {e}")
            gradcam_b64 = None
        
        # Convert original image to base64
        original_img_normalized = original_img / 255.0
        original_b64 = image_to_base64(original_img_normalized)
        
        return jsonify({
            'success': True,
            'prediction': prediction['class'],
            'confidence': f"{prediction['confidence'] * 100:.2f}%",
            'scores': prediction['all_scores'],
            'uploaded_image': original_b64,
            'gradcam_image': gradcam_b64,
            'filename': filename
        })
    
    except Exception as e:
        print(f"Error in /api/predict: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': 'Internal server error'}), 500


@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/health')
def health_check():
    """Health check endpoint"""
    model_loaded = MODEL is not None
    return jsonify({
        'status': 'ok',
        'model_loaded': model_loaded,
        'classes': CLASS_NAMES
    })


# ==================== Error Handlers ====================

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    return jsonify({'error': 'File too large. Maximum size is 16MB'}), 413


@app.errorhandler(404)
def not_found(error):
    """Handle 404 error"""
    return jsonify({'error': 'Page not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 error"""
    return jsonify({'error': 'Internal server error'}), 500


# ==================== Main ====================

if __name__ == '__main__':
    # Load model on startup
    print("=" * 60)
    print("STARTING FLASK APPLICATION")
    print("=" * 60)
    
    if not load_trained_model():
        print("WARNING: Model not loaded. Please train the model first!")
        print("Run: python train_model.py")
    
    print("\nStarting Flask server...")
    print("Open browser and go to: http://localhost:5000")
    print("=" * 60)
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
