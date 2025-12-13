import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import Mock, AsyncMock
from fastapi.testclient import TestClient
from PIL import Image
import numpy as np

from app.main import app
from app.api.dependencies import get_model

class MockModel:
    def __init__(self):
        self._input_shape = (None, 64, 64, 1)
        self._output_shape = (None, 1)
        self._layers = [Mock() for _ in range(15)]
        self._trainable_weights = [
            Mock(shape=(3, 3, 1, 64)),      # Conv2D اول
            Mock(shape=(64,)),              # Bias اول
            Mock(shape=(3, 3, 64, 256)),    # Conv2D دوم
            Mock(shape=(256,)),             # Bias دوم
        ]
    
    def predict(self, x, verbose=0):
        return np.array([[0.8]])  # TB prediction

    @property
    def input_shape(self):
        return self._input_shape

    @property
    def output_shape(self):
        return self._output_shape

    @property
    def layers(self):
        return self._layers

    @property
    def trainable_weights(self):
        return self._trainable_weights

@pytest.fixture
def mock_model():
    """Mock model for testing"""
    return MockModel()

@pytest.fixture
def test_client(mock_model):
    """FastAPI test client with mocked model"""
    # Override the get_model dependency
    app.dependency_overrides[get_model] = lambda: mock_model
    client = TestClient(app)
    yield client
    # Cleanup
    app.dependency_overrides.clear()

@pytest.fixture
def sample_tb_image():
    """Create a sample TB test image"""
    img = Image.new('L', (64, 64), color=100)  # Grayscale image
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
        img.save(tmp.name)
        yield tmp.name
    os.unlink(tmp.name)

@pytest.fixture
def sample_normal_image():
    """Create a sample Normal test image"""
    img = Image.new('L', (64, 64), color=200)  # Grayscale image
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
        img.save(tmp.name)
        yield tmp.name
    os.unlink(tmp.name)

@pytest.fixture
def invalid_image_file():
    """Create an invalid test file"""
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tmp:
        tmp.write(b"Not an image")
        yield tmp.name
    os.unlink(tmp.name)

@pytest.fixture
def sample_image_bytes():
    """Create sample image bytes"""
    img = Image.new('L', (64, 64), color=150)
    import io
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    return img_bytes.read()