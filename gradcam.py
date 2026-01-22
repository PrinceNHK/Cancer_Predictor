"""
Grad-CAM (Gradient-weighted Class Activation Mapping) Implementation
For visualizing important regions in CNN predictions
"""

import numpy as np
import cv2
import tensorflow as tf
from tensorflow.keras import models
import matplotlib.pyplot as plt
import io
import base64
from PIL import Image


class GradCAM:
    """
    Grad-CAM visualization for convolutional neural networks
    """
    
    def __init__(self, model, layer_name):
        """
        Initialize Grad-CAM
        
        Args:
            model: Trained Keras model
            layer_name: Name of the convolutional layer to visualize
        """
        self.model = model
        self.layer_name = layer_name
        
        # Create a model that outputs both predictions and the specified layer output
        self.grad_model = models.Model(
            [model.inputs],
            [model.get_layer(layer_name).output, model.output]
        )
    
    def generate(self, img_array, pred_index=None):
        """
        Generate Grad-CAM heatmap
        
        Args:
            img_array: Input image array (1, H, W, 3)
            pred_index: Index of predicted class (if None, uses argmax)
        
        Returns:
            heatmap: Grad-CAM heatmap
        """
        with tf.GradientTape() as tape:
            conv_outputs, predictions = self.grad_model(img_array)
            
            if pred_index is None:
                pred_index = tf.argmax(predictions[0])
            
            class_channel = predictions[:, pred_index]
        
        # Compute gradients
        grads = tape.gradient(class_channel, conv_outputs)
        
        # Global average pooling of gradients
        pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
        
        # Weight the conv_outputs by the pooled_grads
        conv_outputs = conv_outputs[0]
        heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
        heatmap = tf.squeeze(heatmap)
        
        # Normalize heatmap
        heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
        
        return heatmap.numpy()
    
    def overlay_heatmap(self, img_array, heatmap, alpha=0.4):
        """
        Overlay Grad-CAM heatmap on original image
        
        Args:
            img_array: Original image array (H, W, 3) with values in [0, 1]
            heatmap: Grad-CAM heatmap (H', W')
            alpha: Transparency of heatmap overlay
        
        Returns:
            overlaid_image: Image with heatmap overlay
        """
        # Resize heatmap to match image size
        heatmap = cv2.resize(heatmap, (img_array.shape[1], img_array.shape[0]))
        
        # Convert to uint8 for coloring
        heatmap_uint8 = (heatmap * 255).astype(np.uint8)
        heatmap_colored = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
        heatmap_colored = heatmap_colored / 255.0
        
        # Convert BGR to RGB
        heatmap_colored = cv2.cvtColor(heatmap_colored, cv2.COLOR_BGR2RGB)
        
        # Overlay on original image
        overlaid = cv2.addWeighted(img_array, 1 - alpha, heatmap_colored, alpha, 0)
        
        return overlaid, heatmap


def visualize_gradcam(model, img_array, layer_name='conv2d_11', pred_index=None):
    """
    Generate and visualize Grad-CAM
    
    Args:
        model: Trained Keras model
        img_array: Input image array (1, H, W, 3)
        layer_name: Name of convolutional layer to visualize
        pred_index: Index of class to visualize
    
    Returns:
        overlaid_image: Image with heatmap overlay
        heatmap: Raw heatmap
    """
    gradcam = GradCAM(model, layer_name)
    heatmap = gradcam.generate(img_array, pred_index)
    overlaid_image, _ = gradcam.overlay_heatmap(img_array[0], heatmap)
    
    return overlaid_image, heatmap


def gradcam_to_base64(image_array):
    """
    Convert image array to base64 string for HTML embedding
    
    Args:
        image_array: Image array with values in [0, 1]
    
    Returns:
        base64_string: Encoded image string
    """
    # Convert to uint8
    if image_array.dtype == np.float32 or image_array.dtype == np.float64:
        image_array = (image_array * 255).astype(np.uint8)
    
    # Convert RGB to BGR for cv2
    if len(image_array.shape) == 3 and image_array.shape[2] == 3:
        image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
    
    # Encode to PNG
    success, encoded_image = cv2.imencode('.png', image_array)
    
    if success:
        # Convert to base64
        base64_string = base64.b64encode(encoded_image).decode()
        return f"data:image/png;base64,{base64_string}"
    
    return None
