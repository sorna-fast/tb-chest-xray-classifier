import os
import uuid
from fastapi import UploadFile, HTTPException

def save_temp_file(file: UploadFile) -> str:
    """
    Save uploaded file to temporary location
    
    Args:
        file: Uploaded file from FastAPI
    
    Returns:
        str: Path to the saved temporary file
    """
    file_extension = os.path.splitext(file.filename)[1]
    temp_filename = f"temp_{uuid.uuid4()}{file_extension}"
    temp_path = f"app/static/temp/{temp_filename}"
    
    # Create temp directory if it doesn't exist
    os.makedirs("app/static/temp", exist_ok=True)
    
    try:
        # Save file content to temporary location
        with open(temp_path, "wb") as buffer:
            content = file.file.read()
            buffer.write(content)
        return temp_path
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving file: {str(e)}")

def cleanup_temp_file(temp_path: str):
    """
    Remove temporary file after processing
    
    Args:
        temp_path: Path to the temporary file to remove
    """
    if os.path.exists(temp_path):
        os.remove(temp_path)