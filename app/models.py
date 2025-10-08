import tensorflow as tf
import numpy as np
import os

def load_model():
    """
    Load the trained TB classification model
    
    Returns:
        Loaded Keras model
    """
    model_path = "model/best_model_epoch.keras"
    
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at: {model_path}")
    
    print(f"📦 Loading model from: {model_path}")
    model = tf.keras.models.load_model(model_path)
    print("✅ Model loaded successfully!")
    
    return model

def predict_image(model, image_path, img_size=(64, 64)):
    """
    Predict class for a single X-ray image
    
    Args:
        model: Loaded Keras model
        image_path: Path to the image file
        img_size: Target image size for model input
    
    Returns:
        tuple: (predicted_class, confidence)
    """
    try:
        # Load and preprocess image (grayscale)
        img = tf.keras.utils.load_img(
            image_path, 
            target_size=img_size, 
            color_mode='grayscale'
        )
        
        # Convert to array and normalize
        img_array = tf.keras.utils.img_to_array(img) / 255.0
        img_batch = img_array[np.newaxis, ...]  # Add batch dimension
        
        # Make prediction
        predictions = model.predict(img_batch, verbose=0)
        confidence = float(predictions[0][0]) * 100
        
        # Determine class based on threshold
        predicted_class = "Tuberculosis" if predictions[0][0] > 0.5 else "Normal"
        
        return predicted_class, confidence
        
    except Exception as e:
        raise Exception(f"Error in prediction: {str(e)}")

def preprocess_image(image_file):
    """
    Preprocess uploaded image for model prediction
    
    Args:
        image_file: Uploaded file object
    
    Returns:
        Preprocessed image batch
    """
    # Load image from file-like object
    img = tf.keras.utils.load_img(
        image_file, 
        target_size=(64, 64), 
        color_mode='grayscale'
    )
    img_array = tf.keras.utils.img_to_array(img) / 255.0
    return img_array[np.newaxis, ...]