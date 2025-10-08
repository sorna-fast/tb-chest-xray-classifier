from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from contextlib import asynccontextmanager
from app.models import load_model, predict_image
from app.schemas import PredictionResponse
import os
import uuid
from pathlib import Path

# Global model variable
model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup - load model
    global model
    try:
        model = load_model()
        print("✅ Model loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        raise e
    
    yield  # Application runs here
    
    # Shutdown (optional cleanup)
    print("🔴 Application shutting down...")

app = FastAPI(
    title="TB Chest X-Ray Classification API",
    description="A deep learning API for detecting Tuberculosis from chest X-ray images",
    version="1.0.0",
    lifespan=lifespan 
)

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
def read_root():
    """Serve the main HTML page"""
    with open("app/static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/predict/", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    """
    Predict Tuberculosis from chest X-ray image
    
    - **file**: X-ray image file (JPG, JPEG, PNG)
    """
    # Validate file type
    if not file.content_type.startswith('image/'):
        raise HTTPException(
            status_code=400, 
            detail="File must be an image (JPG, JPEG, PNG)"
        )
    
    # Generate unique filename
    file_extension = os.path.splitext(file.filename)[1]
    temp_filename = f"temp_{uuid.uuid4()}{file_extension}"
    temp_path = f"app/static/temp/{temp_filename}"
    
    # Create temp directory if not exists
    os.makedirs("app/static/temp", exist_ok=True)
    
    # Save uploaded file temporarily
    try:
        with open(temp_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving file: {str(e)}")
    
    try:
        # Make prediction
        predicted_class, confidence = predict_image(model, temp_path)
        
        return PredictionResponse(
            filename=file.filename,
            result=predicted_class,
            confidence=round(confidence, 2),
            class_names=["Normal", "Tuberculosis"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")
    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy", 
        "model_loaded": model is not None,
        "service": "TB Chest X-Ray Classification API"
    }

@app.get("/model-info")
def model_info():
    """Get information about the loaded model"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "model_name": "TB Chest X-Ray Classifier",
        "input_shape": model.input_shape,
        "output_shape": model.output_shape,
        "layers": len(model.layers),
        "trainable_params": sum([w.shape.num_elements() for w in model.trainable_weights])
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
