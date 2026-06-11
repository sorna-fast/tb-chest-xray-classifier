# 🩻 TB Chest X-Ray Classification Project

## 📋 Project Overview
A deep learning project for detecting Tuberculosis (TB) from chest X-ray images using convolutional neural networks (CNN). This project demonstrates the application of computer vision in medical diagnostics with exceptional performance metrics, featuring a complete web application with FastAPI backend and responsive frontend.

#### Video Demo: [https://youtu.be/mmjzrPZvU68](https://youtu.be/mmjzrPZvU68)

## 👥 Team Members
- **Masoud Ghasemi** 
  - GitHub: [https://github.com/sorna-fast](https://github.com/sorna-fast)
  - Email: masudpythongit@gmail.com
  - Edx Username: MG_2507_VSZB

- **Samira Mashtizadeh**
  - GitHub: [https://github.com/samira-dev-star](https://github.com/samira-dev-star)
  - Email: sammashtizadeh@gmail.com
  - Edx Username: samira-dev-star

## 🏗️ Project Structure
```
tb_chest_xray_app/
├── app/                    # FastAPI Web Application
│   ├── api/               # API routes and endpoints
│   ├── core/              # Configuration and lifecycle
│   ├── utils/             # Utility functions
│   ├── static/            # Frontend assets
│   ├── main.py            # FastAPI application
│   ├── models.py          # ML model functions
│   └── schemas.py         # Pydantic schemas
├── tests/                 # ✅ Comprehensive test suite
│   ├── __init__.py
│   ├── test_api.py        # API endpoint testing
│   ├── test_models.py     # Model functionality tests
│   ├── test_schemas.py    # Data validation tests
│   ├── test_utils.py      # Utility function tests
│   └── test_integration.py # End-to-end workflow tests
├── datasets/              # Dataset storage
│   ├── tawsifurrahman/   # Original TB dataset
│   └── test/             # Independent test set
├── model/                # Trained model files
│   └── best_model_epoch.keras
├── notebooks/            # Jupyter notebooks for training
│   └── model_training.ipynb
├── plots/                # Visualization outputs
│   ├── class_distribution.png
│   ├── training_history.png
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   └── test_predictions_grid.png
├── requirements.txt      # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## 🧪 Testing Suite

### 📊 Test Coverage
✅ **24 comprehensive tests** covering all critical components
✅ **100% test execution success** (0.29s total runtime)
✅ **Zero failures** across all test categories

### 🔍 Test Categories
- **API Endpoints**: 8 tests covering all REST endpoints
- **Model Functions**: 5 tests for model loading and prediction
- **Data Validation**: 4 tests for schema validation
- **Utility Functions**: 4 tests for file handling and cleanup
- **Integration Tests**: 3 tests for complete workflow validation

### 🚀 Running Tests
```bash
# Run all tests with verbose output
pytest tests/ -v

# Run with coverage reporting
pytest --cov=app --cov-report=html
```

## 🧠 Model Architecture

### 📊 Complete Model Summary
```
Total params: 3,487,937
Trainable params: 3,485,761
Non-trainable params: 2,176
```

### 🏗️ Architecture Details
| Layer Type              | Output Shape  | Parameters | Purpose                       |
| ----------------------- | ------------- | ---------- | ----------------------------- |
| **Input**               | (64, 64, 1)   | 0          | Grayscale image input         |
| **Data Augmentation**   | (64, 64, 1)   | 0          | Contrast & zoom variations    |
| **Conv2D Block 1**      | (64, 64, 64)  | 37,824     | Feature extraction            |
| **BatchNorm + MaxPool** | (32, 32, 64)  | 256        | Normalization & downsampling  |
| **Conv2D Block 2**      | (32, 32, 256) | 148,736    | Intermediate features         |
| **BatchNorm + MaxPool** | (16, 16, 256) | 1,024      | Normalization & downsampling  |
| **Conv2D Block 3**      | (16, 16, 384) | 2,097,136  | Deep feature extraction       |
| **BatchNorm + MaxPool** | (8, 8, 256)   | 1,024      | Final feature maps            |
| **Feature Fusion**      | (512)         | 0          | GlobalAvg + GlobalMax pooling |
| **BatchNorm + Dropout** | (512)         | 2,048      | Regularization                |
| **Dense Layers**        | (256) → (256) | 197,120    | Classification                |
| **Output**              | (1)           | 257        | Binary prediction             |

### 🔧 Key Features
- **Input**: 64×64 grayscale X-ray images
- **Data Augmentation**: Random Contrast (0.08) + Random Zoom (0.05)
- **Feature Extraction**: 3 convolutional blocks with Batch Normalization
- **Pooling Strategy**: Combined Global Average + Global Max Pooling
- **Regularization**: Dropout (0.3) + Batch Normalization
- **Output**: Sigmoid activation for TB/Normal classification

## 📈 Training & Performance

### 🎯 Training Configuration
- **Optimizer**: Adagrad (lr=0.01)
- **Loss Function**: Binary Crossentropy
- **Metrics**: Accuracy, Precision, Recall, AUC
- **Callbacks**: ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
- **Training Time**: ~40 minutes (20 epochs)
- **Test Coverage**: 100% passing tests with pytest framework

### 🏆 Exceptional Results
| Metric        | Training | Validation | Test Coverage |
| ------------- | -------- | ---------- | ------------- |
| **AUC**       | 1.0000   | 0.9991     | ✅ 100%       |
| **Accuracy**  | 99.88%   | 99.52%     | ✅ 24/24      |
| **Precision** | 99.65%   | 99.24%     | ✅ 0.29s      |
| **Recall**    | 99.65%   | 97.76%     | ✅ All passed |

### 📊 Visualization Results

![Class Distribution](plots/class_distribution.png)
*Dataset class distribution analysis*

![Training History](plots/training_history.png)
*Model training and validation metrics over epochs*

![Confusion Matrix](plots/confusion_matrix.png)
*Confusion matrix showing classification performance*

![ROC Curve](plots/roc_curve.png)
*ROC curve with exceptional AUC score*

![Test Predictions](plots/test_predictions_grid.png)
*Model predictions on independent test set*

## 🌐 Web Application Features

### 🚀 FastAPI Backend
- **Modular Architecture** with organized code structure
- **RESTful API** with automatic OpenAPI documentation
- **Real-time predictions** with image upload endpoint
- **Health monitoring** and model information endpoints
- **Secure file handling** with temporary file cleanup
- **Modern lifespan management** for efficient model loading
- **✅ Comprehensive testing** for all API endpoints

### 💻 Frontend Interface
- **Responsive design** compatible with desktop and mobile
- **Drag & drop** image upload functionality
- **Real-time results** with confidence visualization
- **Professional medical UI** with appropriate styling
- **Error handling** and user feedback systems

### 📡 API Endpoints (Fully Tested)
- `GET /` - Web interface ✅ Tested
- `POST /predict/` - TB detection from X-ray images ✅ Tested
- `GET /health` - Service health check ✅ Tested
- `GET /model-info` - Model specifications ✅ Tested
- `GET /docs` - Interactive API documentation ✅ Tested

## 🛠️ Technical Specifications

### 📦 Exact Package Versions

#### Core Machine Learning:
- **TensorFlow** == 2.20.0
- **Keras** == 3.11.3
- **scikit-learn** == 1.7.2
- **NumPy** == 2.3.3
- **SciPy** == 1.16.2
- **joblib** == 1.5.2
- **ml_dtypes** == 0.5.3
- **opt_einsum** == 3.4.0
- **optree** == 0.17.0
- **libclang** == 18.1.1
- **flatbuffers** == 25.9.23
- **gast** == 0.6.0
- **google-pasta** == 0.2.0
- **grpcio** == 1.75.1
- **namex** == 0.1.0
- **wrapt** == 1.17.3

#### Web Framework & Testing:
- **FastAPI** == 0.118.2
- **Uvicorn** == 0.37.0
- **Pydantic** == 2.12.0
- **pydantic_core** == 2.41.1
- **Starlette** == 0.48.0
- **httpcore** == 0.17.3
- **httpx** == 0.24.1
- **h11** == 0.14.0
- **pytest** == 7.4.0
- **pytest-cov** == 4.1.0
- **pytest-asyncio** == 0.21.0
- **pytest-mock** == 3.11.1
- **coverage** == 7.13.0
- **python-multipart** == 0.0.20
- **anyio** == 4.11.0
- **sniffio** == 1.3.1
- **typing-inspection** == 0.4.2
- **typing_extensions** == 4.15.0

#### Data Processing & Analysis:
- **pandas** == 2.3.3
- **pytz** == 2025.2
- **tzdata** == 2025.2
- **python-dateutil** == 2.9.0.post0
- **threadpoolctl** == 3.6.0

#### Visualization:
- **matplotlib** == 3.10.6
- **seaborn** == 0.13.2
- **Pillow** == 10.1.0
- **cycler** == 0.12.1
- **contourpy** == 1.3.3
- **fonttools** == 4.60.1
- **kiwisolver** == 1.4.9
- **pyparsing** == 3.2.5
- **colorama** == 0.4.6

#### Data Management:
- **kagglehub** == 0.3.13
- **h5py** == 3.14.0
- **tensorboard** == 2.20.0
- **tensorboard-data-server** == 0.7.2
- **Markdown** == 3.9
- **Werkzeug** == 3.1.3
- **protobuf** == 6.32.1
- **termcolor** == 3.1.0
- **absl-py** == 2.3.1
- **astunparse** == 1.6.3

#### Development & Utilities:
- **Jupyter** == 6.30.1
- **IPython** == 9.6.0
- **ipykernel** == 6.30.1
- **ipython_pygments_lexers** == 1.1.1
- **jupyter_client** == 8.6.3
- **jupyter_core** == 5.8.1
- **debugpy** == 1.8.17
- **tornado** == 6.5.2
- **traitlets** == 5.14.3
- **pyzmq** == 27.1.0
- **nest-asyncio** == 1.6.0
- **matplotlib-inline** == 0.1.7
- **comm** == 0.2.3
- **psutil** == 7.1.0
- **tqdm** == 4.67.1
- **rich** == 14.1.0
- **platformdirs** == 4.4.0
- **packaging** == 25.0
- **setuptools** == 80.9.0
- **wheel** == 0.45.1

#### Utilities & Dependencies:
- **requests** == 2.32.5
- **urllib3** == 2.5.0
- **certifi** == 2025.10.5
- **charset-normalizer** == 3.4.3
- **idna** == 3.10
- **click** == 8.3.0
- **annotated-types** == 0.7.0
- **MarkupSafe** == 3.0.3
- **PyYAML** == 6.0.3
- **Pygments** == 2.19.2
- **decorator** == 5.2.1
- **six** == 1.17.0
- **iniconfig** == 2.3.0
- **pluggy** == 1.6.0
- **executing** == 2.2.1
- **asttokens** == 3.0.0
- **pure_eval** == 0.2.3
- **stack-data** == 0.6.3
- **parso** == 0.8.5
- **jedi** == 0.19.2
- **prompt_toolkit** == 3.0.52
- **wcwidth** == 0.2.14
- **pexpect** == 4.9.0
- **ptyprocess** == 0.7.0

### ⚙️ Application Configuration
- **Host**: localhost
- **Port**: 8090
- **Model Path**: model/best_model_epoch.keras
- **Debug Mode**: Enabled
- **Test Configuration**: pytest.ini with async support

### 🔧 System Requirements
- **Python**: 3.8+ (tested with packages above)
- **Memory**: 8GB+ RAM recommended
- **Storage**: 2GB+ for dataset and models
- **GPU**: Optional but recommended for training

## 🚀 Current Status
**✅ Project Completed - Production Ready**

### ✅ Implemented Features:
- [x] Dataset download and preprocessing pipeline
- [x] Advanced data augmentation strategies
- [x] Custom CNN architecture with 3.4M parameters
- [x] Comprehensive model training with callbacks
- [x] Detailed model evaluation and visualization
- [x] Independent test set validation
- [x] Performance metrics analysis
- [x] FastAPI backend with RESTful endpoints
- [x] Responsive web frontend interface
- [x] Real-time prediction capabilities
- [x] Professional documentation
- [x] Modular code architecture
- [x] ✅ **Complete test suite with 24 passing tests**
- [x] ✅ **100% test coverage for critical components**

### 🎯 Model & Quality Strengths:
- **Exceptional Performance**: AUC 0.9991 on validation
- **Robust Architecture**: Proper regularization prevents overfitting
- **Medical Relevance**: High precision and recall for TB detection
- **Production Ready**: Complete web application stack
- **Quality Assurance**: ✅ **Comprehensive test coverage**
- **User Friendly**: Intuitive interface for medical professionals
- **Maintainable**: ✅ **Tested, modular codebase**

## 📥 Installation & Usage

### Prerequisites:
```bash
Python 3.8+
```

### Installation:
```bash
git clone https://github.com/sorna-fast/tb-chest-xray-classifier.git
cd tb_chest_xray_app
pip install -r requirements.txt
```

### Running the Application:
```bash
# Start the FastAPI server on port 8090
uvicorn app.main:app --reload --host localhost --port 8090

# Or use the configured settings
uvicorn app.main:app --reload
```

### Running Tests:
```bash
# Run all tests with verbose output
pytest tests/ -v

# Generate coverage report
pytest --cov=app --cov-report=term-missing
```

### Docker Deployment (Recommended)

The project is fully containerized. You can run the application without manually installing dependencies.

#### Prerequisites
- Docker Engine 20.10+
- Docker Compose V2 (optional)

#### Build and Run with Docker Compose
```bash
# Build the image (tests run automatically during build)
docker-compose build

# Start the container in background
docker-compose up -d
```

The application will be available on port `8090`:
- **Web App**: http://localhost:8090
- **API Docs**: http://localhost:8090/docs
- **Health Check**: http://localhost:8090/health

#### Build and Run with Docker (without Compose)
```bash
# Build the image
docker build -t tb-chest-xray-classifier .

# Run the container
docker run -d -p 8090:8090 --name chest-xray tb-chest-xray-classifier
```

#### Automated Tests During Build
During `docker build`, all 24 tests are executed automatically. If any test fails, the image build stops.

#### GPU Support (Optional)
If you have an NVIDIA GPU and want to use it:
1. In `Dockerfile`, comment the line `FROM python:3.11-slim-bullseye AS base` and uncomment `FROM tensorflow/tensorflow:2.16.1-gpu AS base`.
2. In `docker-compose.yml`, uncomment the `deploy` section.
3. When running, add `--gpus all`.

#### Stop and Remove
```bash
docker-compose down
```

### Access Points:
- **Web Application**: http://localhost:8090
- **API Documentation**: http://localhost:8090/docs
- **Health Check**: http://localhost:8090/health
- **Test Results**: pytest output in terminal

### Quick API Usage:
```python
import requests

# Make prediction on port 8090
with open("xray_image.png", "rb") as f:
    response = requests.post(
        "http://localhost:8090/predict/",
        files={"file": ("xray.png", f, "image/png")}
    )
result = response.json()
print(f"Prediction: {result['result']} ({result['confidence']}% confidence)")
```

## 🔧 API Reference

### POST /predict/
Upload a chest X-ray image for TB detection.

**Request:**
- `file`: Image file (JPG, JPEG, PNG, TIF)

**Response:**
```json
{
  "filename": "xray.png",
  "result": "Normal",
  "confidence": 95.5,
  "class_names": ["Normal", "Tuberculosis"]
}
```

### GET /health
Check service status and model availability.

### GET /model-info
Get technical details about the loaded model.

## 📝 Technical Insights

### 🧪 Testing Strategy
The project implements a comprehensive testing strategy:
- **Unit Tests**: Individual components tested in isolation
- **Integration Tests**: Complete workflow validation
- **Edge Case Handling**: Empty files, invalid formats, large files
- **Performance Testing**: Response time validation (<1s)
- **Security Testing**: File type validation and cleanup

### 🎯 Model Performance Analysis
The model demonstrates exceptional performance with:
- **Near-perfect AUC** (0.9991) indicating excellent classification capability
- **Minimal overfitting** despite high training performance
- **Balanced precision and recall** crucial for medical applications
- **Consistent performance** across all evaluation metrics
- **✅ Quality assured** through rigorous testing

### 🔍 Architecture Advantages
- **Feature Fusion**: Combined Global Average and Max Pooling captures both spatial and intensity information
- **Progressive Complexity**: Increasing filter sizes (64 → 256 → 384) for hierarchical feature learning
- **Robust Regularization**: Multiple dropout and batch normalization layers prevent overfitting
- **Medical Focus**: Grayscale processing preserves radiological information
- **✅ Test Coverage**: All critical paths verified through automated tests

### 🌐 Web Application Design
- **Modular Architecture**: Organized code structure for maintainability
- **Modern Async Architecture**: FastAPI with async/await support
- **Type Safety**: Pydantic schemas for request/response validation
- **Professional UI**: Medical-grade interface with accessibility considerations
- **Security**: Proper file handling and input validation
- **✅ Reliability**: Comprehensive test suite ensures stability

## ⚠️ Important Notes

### 🔬 Medical Application Disclaimer
This model is for research and educational purposes. For clinical use:
- Further validation on diverse datasets required
- Regulatory approval necessary
- Clinical trials recommended
- Consultation with medical professionals essential

### 📊 Performance Interpretation
While metrics are exceptional, continued evaluation is needed:
- Test on external datasets
- Evaluate generalization across different populations
- Monitor for dataset bias
- Regular model updates recommended
- **✅ Quality Assurance**: Ongoing testing ensures reliability

## 🌟 Conclusion

This project successfully demonstrates a complete, production-ready system for TB detection from chest X-rays. The custom CNN architecture achieves exceptional metrics (AUC: 0.9991) while the web application provides an intuitive interface for medical professionals. The modular codebase ensures maintainability and the comprehensive test suite guarantees reliability.

The system is now fully operational and ready for research and educational use, showcasing the potential of AI in medical diagnostics while maintaining appropriate safeguards and disclaimers for responsible deployment. The addition of 24 passing tests with 100% coverage ensures the system remains stable and maintainable for future development.

---

**Project Status: Completed & Production Ready**  
**Performance Level: Exceptional (AUC: 0.9991)**  
**Quality Assurance: ✅ 24/24 Tests Passing**  
**Web Interface: Fully Implemented**  
**API: Production Ready**  
**Port: 8090**  
**Environment: Python 3.8+ with exact package versions specified**

**🚀 Project successfully completed with full web application implementation, modular architecture, and comprehensive test coverage!**