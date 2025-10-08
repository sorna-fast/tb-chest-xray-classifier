from contextlib import asynccontextmanager
from app.models import load_model
from app.api.dependencies import get_model_state

@asynccontextmanager
async def lifespan(app):
    """
    Manage application lifecycle - load model on startup
    This runs when the application starts and stops
    """
    # Startup: Load the ML model
    try:
        model = load_model()
        get_model_state().model = model
        print("✅ Model loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        raise e
    
    # Application runs here
    yield
    
    # Shutdown: Cleanup (optional)
    print("🔴 Application shutting down...")