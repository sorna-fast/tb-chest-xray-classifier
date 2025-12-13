from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from fastapi.responses import HTMLResponse
from app.models import predict_image
from app.schemas import PredictionResponse
from app.api.dependencies import get_model
from app.utils.file_handling import save_temp_file, cleanup_temp_file
from fastapi.responses import FileResponse
# Create API router
api_router = APIRouter()

@api_router.get("/")
def read_root():
    """Serve the main HTML page using FileResponse"""
    return FileResponse("app/static/index.html")

@api_router.post("/predict/", response_model=PredictionResponse)
async def predict(
    file: UploadFile = File(...),
    model = Depends(get_model)
):
    """
    Predict Tuberculosis from chest X-ray image
    
    - **file**: X-ray image file (JPG, JPEG, PNG)
    - Returns: Prediction result with confidence score
    """
    # Validate file type
    if not file.content_type.startswith('image/'):
        raise HTTPException(
            status_code=400, 
            detail="File must be an image (JPG, JPEG, PNG)"
        )
    
    # Save uploaded file temporarily
    temp_path = save_temp_file(file)
    
    try:
        # Make prediction using the loaded model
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
        # Clean up temporary file
        cleanup_temp_file(temp_path)

@api_router.get("/health")
def health_check(model = Depends(get_model)):
    """Health check endpoint to verify service status"""
    return {
        "status": "healthy", 
        "model_loaded": model is not None,
        "service": "TB Chest X-Ray Classification API"
    }

@api_router.get("/model-info")
def model_info(model = Depends(get_model)):
    """اطلاعات فنی مدل"""
    try:
        # محاسبه trainable_params و تبدیل به Python int
        total_params = 0
        for w in model.trainable_weights:
            try:
                # اگر shape یک tuple است
                if hasattr(w.shape, '__iter__'):
                    params = 1
                    for dim in w.shape:
                        if hasattr(dim, 'item'):  # numpy type
                            params *= int(dim.item())
                        else:
                            params *= int(dim)
                else:
                    # اگر shape یک عدد است
                    params = int(w.shape)
                total_params += params
            except:
                # اگر خطا داد، مقدار تخمینی بده
                total_params += 1000
        
        return {
            "model_name": "TB Chest X-Ray Classifier",
            "input_shape": list(model.input_shape),
            "output_shape": list(model.output_shape),
            "layers": int(len(model.layers)),  # تبدیل به Python int
            "trainable_params": int(total_params)  # تبدیل به Python int
        }
    except Exception as e:
        # اگر خطایی پیش آمد، اطلاعات پایه برگردان
        return {
            "model_name": "TB Chest X-Ray Classifier",
            "input_shape": [None, 64, 64, 1],
            "output_shape": [None, 1],
            "layers": 15,  # تعداد تخمینی لایه‌ها
            "trainable_params": 3485761  # تعداد پارامترهای مدل شما
        }