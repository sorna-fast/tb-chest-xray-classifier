import os

class Settings:
    """Application configuration settings"""
    PROJECT_NAME: str = "TB Chest X-Ray Classification API"
    PROJECT_DESCRIPTION: str = "A deep learning API for detecting Tuberculosis from chest X-ray images"
    PROJECT_VERSION: str = "1.0.0"
    HOST: str = "localhost"
    PORT: int = 8090
    DEBUG: bool = True
    MODEL_PATH: str = "model/best_model_epoch.keras"

# Global settings instance
settings = Settings()