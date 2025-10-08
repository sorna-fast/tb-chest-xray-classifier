import tensorflow as tf
import numpy as np
from app.core.config import settings

def load_model():
    """
    Load the trained TensorFlow/Keras model from file
    
    Returns:
        Loaded Keras model ready for predictions
    """
    return tf.keras.models.load_model(settings.MODEL_PATH)

def predict_image(model, image_path, img_size=(64, 64)):
    """
    Predict class for a single X-ray image
    
    Args:
        model: Loaded Keras model
        image_path: Path to the image file
        img_size: Target image size for model input
    
    Returns:
        tuple: (predicted_class, confidence_percentage)
    """
    # Load and preprocess image as grayscale
    img = tf.keras.utils.load_img(
        image_path, 
        target_size=img_size, 
        color_mode='grayscale'
    )
    
    # Convert to array and normalize pixel values to [0, 1]
    img_array = tf.keras.utils.img_to_array(img) / 255.0
    img_batch = img_array[np.newaxis, ...]  # Add batch dimension
    
    # Make prediction (disable verbose output)
    predictions = model.predict(img_batch, verbose=0)
    confidence = float(predictions[0][0]) * 100
    
    # Determine class based on threshold (0.5 for binary classification)
    predicted_class = "Tuberculosis" if predictions[0][0] > 0.5 else "Normal"
    
    return predicted_class, confidence