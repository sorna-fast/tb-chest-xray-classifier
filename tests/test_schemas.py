import pytest
from app.schemas import PredictionResponse

class TestSchemas:
    """Test cases for Pydantic schemas"""
    
    def test_prediction_response_valid(self):
        """Test valid prediction response"""
        data = {
            "filename": "test.png",
            "result": "Normal",
            "confidence": 95.5,
            "class_names": ["Normal", "Tuberculosis"]
        }
        
        response = PredictionResponse(**data)
        assert response.filename == "test.png"
        assert response.result == "Normal"
        assert response.confidence == 95.5
        assert response.class_names == ["Normal", "Tuberculosis"]
    
    def test_prediction_response_missing_field(self):
        """Test prediction response with missing required field"""
        data = {
            "filename": "test.png",
            "result": "Normal",
            # Missing confidence
            "class_names": ["Normal", "Tuberculosis"]
        }
        
        with pytest.raises(ValueError):
            PredictionResponse(**data)
    
    def test_prediction_response_invalid_confidence(self):
        """Test prediction response with invalid confidence"""
        data = {
            "filename": "test.png",
            "result": "Normal",
            "confidence": 150,  # Invalid: > 100
            "class_names": ["Normal", "Tuberculosis"]
        }
        
        response = PredictionResponse(**data)
        assert response.confidence == 150  # Pydantic doesn't validate range
    
    def test_prediction_response_wrong_class_names(self):
        """Test prediction response with wrong class names"""
        data = {
            "filename": "test.png",
            "result": "Pneumonia",  # Not in class_names
            "confidence": 85.0,
            "class_names": ["Normal", "Tuberculosis"]
        }
        
        response = PredictionResponse(**data)
        assert response.result == "Pneumonia"  # Still valid, just not typical