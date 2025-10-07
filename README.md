# 🩻 TB Chest X-Ray Classification Project

## 📋 Project Overview
A deep learning project for detecting Tuberculosis (TB) from chest X-ray images using convolutional neural networks (CNN). This project demonstrates the application of computer vision in medical diagnostics with exceptional performance metrics.

## 👥 Team Members
- **Masoud Ghasemi** 
  - GitHub: [https://github.com/sorna-fast](https://github.com/sorna-fast)
  - Email: masudpythongit@gmail.com

- **Samira Mashtizadeh**
  - GitHub: [https://github.com/samira-dev-star](https://github.com/samira-dev-star)
  - Email: sammashtizadeh@gmail.com

## 🏗️ Project Structure
```
tb_chest_xray_app/
├── datasets/                 # Dataset storage
│   ├── tawsifurrahman/      # Original TB dataset
│   └── test/                # Independent test set
├── model/                   # Trained model files
│   └── best_model_epoch.keras
├── notebooks/               # Jupyter notebooks for training
│   └── model_training.ipynb
├── plots/                   # Visualization outputs
│   ├── class_distribution.png
│   ├── training_history.png
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   └── test_predictions_grid.png
├── requirements.txt         # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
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

### 🏆 Exceptional Results
| Metric        | Training | Validation |
| ------------- | -------- | ---------- |
| **AUC**       | 1.0000   | 0.9991     |
| **Accuracy**  | 99.88%   | 99.52%     |
| **Precision** | 99.65%   | 99.24%     |
| **Recall**    | 99.65%   | 97.76%     |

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

## 🛠️ Technical Specifications

### 📦 Exact Package Versions

#### Core Machine Learning:
- **TensorFlow** == 2.20.0
- **Keras** == 3.11.3
- **scikit-learn** == 1.7.2
- **NumPy** == 2.3.3

#### Data Processing & Analysis:
- **pandas** == 2.3.3
- **SciPy** == 1.16.2
- **joblib** == 1.5.2

#### Visualization:
- **matplotlib** == 3.10.6
- **seaborn** == 0.13.2
- **Pillow** == 11.3.0

#### Data Management:
- **kagglehub** == 0.3.13
- **h5py** == 3.14.0

#### Development & Utilities:
- **Jupyter** == 6.30.1
- **IPython** == 9.6.0
- **tqdm** == 4.67.1

### 🔧 System Requirements
- **Python**: 3.8+ (tested with packages above)
- **Memory**: 8GB+ RAM recommended
- **Storage**: 2GB+ for dataset and models
- **GPU**: Optional but recommended for training

## 🚀 Current Status
**⚠️ Project In Progress - Development Phase**

### ✅ Completed Features:
- [x] Dataset download and preprocessing pipeline
- [x] Advanced data augmentation strategies
- [x] Custom CNN architecture with 3.4M parameters
- [x] Comprehensive model training with callbacks
- [x] Detailed model evaluation and visualization
- [x] Independent test set validation
- [x] Performance metrics analysis

### 🎯 Model Strengths:
- **Exceptional Performance**: AUC 0.9991 on validation
- **Robust Architecture**: Proper regularization prevents overfitting
- **Medical Relevance**: High precision and recall for TB detection
- **Visualization**: Comprehensive analysis tools

### 🚧 Upcoming Features:
- [ ] **FastAPI Backend Development**
  - REST API endpoints for predictions
  - Image upload and preprocessing
  - Real-time classification service
- [ ] **Frontend Development**
  - HTML/CSS/JavaScript interface
  - Drag & drop image upload
  - Responsive mobile-friendly design
  - Real-time results visualization
- [ ] **Deployment & Production**
  - Docker containerization
  - Cloud deployment (AWS/Azure/GCP)
  - API documentation with Swagger
  - Performance monitoring

## 📥 Installation & Usage

### Prerequisites:
```bash
Python 3.8+
```

### Exact Installation:
```bash
git clone <repository-url>
cd tb_chest_xray_app
pip install -r requirements.txt
```

### Quick Start:
```python
# Load trained model
from tensorflow.keras.models import load_model
model = load_model('model/best_model_epoch.keras')

# Make predictions
predictions = model.predict(test_images)
```

### Training Reproduction:
```python
# Run the training notebook
jupyter notebook notebooks/model_training.ipynb
```

## 🔮 Next Development Steps

### Phase 1: FastAPI Backend (Next Priority)
- Develop RESTful API endpoints
- Implement image preprocessing pipeline
- Create prediction service
- Add health checks and monitoring

### Phase 2: Frontend Interface
- Design user-friendly web interface
- Implement real-time file upload
- Create results display dashboard
- Add responsive design

### Phase 3: Deployment
- Containerize application with Docker
- Deploy to cloud platform
- Set up CI/CD pipeline
- Performance optimization

## 📝 Technical Insights

### 🎯 Model Performance Analysis
The model demonstrates exceptional performance with:
- **Near-perfect AUC** (0.9991) indicating excellent classification capability
- **Minimal overfitting** despite high training performance
- **Balanced precision and recall** crucial for medical applications
- **Consistent performance** across all evaluation metrics

### 🔍 Architecture Advantages
- **Feature Fusion**: Combined Global Average and Max Pooling captures both spatial and intensity information
- **Progressive Complexity**: Increasing filter sizes (64 → 256 → 384) for hierarchical feature learning
- **Robust Regularization**: Multiple dropout and batch normalization layers prevent overfitting
- **Medical Focus**: Grayscale processing preserves radiological information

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

## 🌟 Conclusion

This project successfully demonstrates state-of-the-art performance in TB detection from chest X-rays using precisely versioned dependencies. The custom CNN architecture achieves exceptional metrics (AUC: 0.9991) while maintaining robustness through careful regularization. The project provides a solid, reproducible foundation for developing a complete medical AI application.

---

*Project Status: Active Development*  
*Next Milestone: FastAPI Backend Integration*  
*Performance Level: Exceptional (AUC: 0.9991)*  
*Environment: Python 3.8+ with exact package versions specified*

**🚀 Ready for the next phase of development with FastAPI and frontend integration!**