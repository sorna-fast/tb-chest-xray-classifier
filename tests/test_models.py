import pytest
import tempfile
import os
import numpy as np
from unittest.mock import Mock, patch

class TestModels:
    """Test cases for ML model functions"""
    
    def test_load_model_success(self):
        """Test model loading succeeds"""
        from app.models import load_model
        # Mock tensorflow load_model
        with patch('app.models.tf.keras.models.load_model') as mock_load:
            mock_model = Mock()
            mock_model.input_shape = (None, 64, 64, 1)
            mock_model.output_shape = (None, 1)
            mock_load.return_value = mock_model
            
            model = load_model()
            assert model is not None
    
    def test_load_model_invalid_path(self):
        """Test model loading fails with invalid path"""
        from app.models import load_model
        from app.core.config import settings
        
        with patch('app.models.tf.keras.models.load_model') as mock_load:
            mock_load.side_effect = FileNotFoundError("Model not found")
            
            with pytest.raises(FileNotFoundError):
                load_model()
    
    def test_predict_image_valid(self, mock_model):
        """Test prediction on valid image"""
        from app.models import predict_image
        
        # Create a mock image
        import tensorflow as tf
        img_array = np.random.rand(64, 64, 1).astype(np.float32)
        
        with patch('app.models.tf.keras.utils.load_img') as mock_load_img:
            mock_img = Mock()
            mock_load_img.return_value = mock_img
            
            with patch('app.models.tf.keras.utils.img_to_array') as mock_to_array:
                mock_to_array.return_value = img_array
                
                predicted_class, confidence = predict_image(mock_model, "dummy_path")
                
                assert predicted_class in ["Normal", "Tuberculosis"]
                assert isinstance(confidence, float)
                assert 0 <= confidence <= 100
    
    def test_predict_image_invalid_path(self, mock_model):
        """Test prediction fails with invalid image path"""
        from app.models import predict_image
        
        with patch('app.models.tf.keras.utils.load_img') as mock_load_img:
            mock_load_img.side_effect = Exception("File not found")
            
            with pytest.raises(Exception):
                predict_image(mock_model, "nonexistent_image.png")
    
    def test_predict_image_wrong_size(self, mock_model):
        """Test prediction with wrong image size"""
        from app.models import predict_image
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
            # Create dummy image file
            import numpy as np
            from PIL import Image
            img = Image.new('L', (100, 100), color=100)
            img.save(tmp.name)
            
            with patch('app.models.tf.keras.utils.load_img') as mock_load_img:
                mock_img = Mock()
                mock_load_img.return_value = mock_img
                
                with patch('app.models.tf.keras.utils.img_to_array') as mock_to_array:
                    mock_to_array.return_value = np.random.rand(100, 100, 1)
                    
                    predicted_class, confidence = predict_image(mock_model, tmp.name)
                    assert predicted_class in ["Normal", "Tuberculosis"]
            
            os.unlink(tmp.name)