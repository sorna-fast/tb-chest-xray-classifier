from pydantic import BaseModel, Field
from typing import List, Optional

class PredictionResponse(BaseModel):
    """Response schema for prediction results"""
    filename: str = Field(..., description="Original filename")
    result: str = Field(..., description="Predicted class (Normal/Tuberculosis)")
    confidence: float = Field(..., description="Confidence score (0-100)")
    class_names: List[str] = Field(..., description="Available class names")

    class Config:
        schema_extra = {
            "example": {
                "filename": "xray_image.png",
                "class": "Normal",
                "confidence": 95.5,
                "class_names": ["Normal", "Tuberculosis"]
            }
        }

class HealthResponse(BaseModel):
    """Response schema for health check"""
    status: str = Field(..., description="Service status")
    model_loaded: bool = Field(..., description="Whether model is loaded")
    service: str = Field(..., description="Service name")

class ModelInfoResponse(BaseModel):
    """Response schema for model information"""
    model_name: str = Field(..., description="Model name")
    input_shape: List[int] = Field(..., description="Model input shape")
    output_shape: List[int] = Field(..., description="Model output shape")
    layers: int = Field(..., description="Number of layers")
    trainable_params: int = Field(..., description="Number of trainable parameters")

class ErrorResponse(BaseModel):
    """Response schema for errors"""
    detail: str = Field(..., description="Error message")