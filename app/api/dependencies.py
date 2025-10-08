from typing import Optional
from tensorflow.keras.models import Model

class ModelState:
    """Global state management for the ML model"""
    def __init__(self):
        self.model: Optional[Model] = None

# Singleton instance for model state
_model_state = ModelState()

def get_model_state() -> ModelState:
    """Get the global model state instance"""
    return _model_state

def get_model():
    """
    Dependency function to provide model to endpoints
    This ensures model is loaded before processing requests
    """
    model_state = get_model_state()
    if model_state.model is None:
        raise RuntimeError("Model not loaded")
    return model_state.model