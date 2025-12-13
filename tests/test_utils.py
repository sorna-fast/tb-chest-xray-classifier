import pytest
import os
from fastapi import UploadFile
from io import BytesIO
from app.utils.file_handling import save_temp_file, cleanup_temp_file

class TestFileHandling:
    """Test cases for file handling utilities"""
    
    def test_save_temp_file_valid(self):
        """Test saving valid temporary file"""
        file_content = b"fake image content"
        
        # روش صحیح ایجاد UploadFile در FastAPI جدید
        file = UploadFile(
            file=BytesIO(file_content),
            filename="test.png"
        )
        # روش جایگزین: استفاده از SpooledTemporaryFile
        from tempfile import SpooledTemporaryFile
        
        temp_file = SpooledTemporaryFile(max_size=10*1024*1024)  # 10MB
        temp_file.write(file_content)
        temp_file.seek(0)
        
        file = UploadFile(
            file=temp_file,
            filename="test.png"
        )
        
        temp_path = save_temp_file(file)
        
        assert os.path.exists(temp_path)
        assert "temp_" in temp_path
        assert temp_path.endswith(".png")
        
        # Cleanup
        cleanup_temp_file(temp_path)
        assert not os.path.exists(temp_path)
    
    def test_save_temp_file_empty(self):
        """Test saving empty file"""
        from tempfile import SpooledTemporaryFile
        
        temp_file = SpooledTemporaryFile(max_size=10*1024*1024)
        temp_file.write(b"")
        temp_file.seek(0)
        
        file = UploadFile(
            file=temp_file,
            filename="empty.png"
        )
        
        temp_path = save_temp_file(file)
        assert os.path.exists(temp_path)
        assert os.path.getsize(temp_path) == 0
        
        cleanup_temp_file(temp_path)
    
    def test_cleanup_nonexistent_file(self):
        """Test cleanup of non-existent file (should not crash)"""
        cleanup_temp_file("nonexistent_file.png")
        # Should not raise exception
    
    def test_save_temp_file_directory_creation(self):
        """Test that temp directory is created if it doesn't exist"""
        # Remove temp directory if it exists
        temp_dir = "app/static/temp"
        if os.path.exists(temp_dir):
            for file in os.listdir(temp_dir):
                os.remove(os.path.join(temp_dir, file))
            os.rmdir(temp_dir)
        
        from tempfile import SpooledTemporaryFile
        
        temp_file = SpooledTemporaryFile(max_size=10*1024*1024)
        temp_file.write(b"content")
        temp_file.seek(0)
        
        file = UploadFile(
            file=temp_file,
            filename="test.png"
        )
        
        temp_path = save_temp_file(file)
        assert os.path.exists(os.path.dirname(temp_path))
        
        cleanup_temp_file(temp_path)