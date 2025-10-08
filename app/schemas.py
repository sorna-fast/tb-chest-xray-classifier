from pydantic import BaseModel, Field
from typing import List

class PredictionResponse(BaseModel):
    """
    Response schema for prediction results
    Defines the structure of API responses
    """
    filename: str = Field(..., description="Original filename")
    result: str = Field(..., description="Predicted class (Normal/Tuberculosis)")
    confidence: float = Field(..., description="Confidence score (0-100)")
    class_names: List[str] = Field(..., description="Available class names")

    class Config:
        # Example for API documentation
        schema_extra = {
            "example": {
                "filename": "xray_image.png",
                "result": "Normal",
                "confidence": 95.5,
                "class_names": ["Normal", "Tuberculosis"]
            }
        }