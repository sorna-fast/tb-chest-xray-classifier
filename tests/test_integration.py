import pytest
import time

class TestIntegration:
    """Integration tests for the complete system"""
    def test_complete_workflow(self, test_client, sample_image_bytes):
        """Test complete workflow: upload → predict → result"""
        # Step 1: Check health
        health_response = test_client.get("/health")
        assert health_response.status_code == 200
        assert health_response.json()["status"] == "healthy"
        
        # Step 2: Get model info
        info_response = test_client.get("/model-info")
        assert info_response.status_code == 200
        info_data = info_response.json()
        
        # بررسی فیلدهای ضروری
        required_fields = ["model_name", "input_shape", "output_shape", "layers", "trainable_params"]
        for field in required_fields:
            assert field in info_data
        
        # Step 3: Upload and predict
        files = {"file": ("integration_test.png", sample_image_bytes, "image/png")}
        predict_response = test_client.post("/predict/", files=files)
        
        assert predict_response.status_code == 200
        result = predict_response.json()
        
        # Step 4: Verify prediction result
        assert result["filename"] == "integration_test.png"
        assert result["result"] in ["Normal", "Tuberculosis"]
        assert isinstance(result["confidence"], (int, float))
        
        print(f"\n✅ Integration test passed!")
        print(f"   Model: {info_data['model_name']}")
        print(f"   Prediction: {result['result']}")
        print(f"   Confidence: {result['confidence']}%")

    def test_concurrent_requests(self, test_client, sample_normal_image):
        """Test handling concurrent requests"""
        import concurrent.futures
        
        def make_prediction():
            with open(sample_normal_image, "rb") as f:
                files = {"file": ("concurrent_test.png", f, "image/png")}
                response = test_client.post("/predict/", files=files)
            return response.status_code
        
        # Make 3 concurrent requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futures = [executor.submit(make_prediction) for _ in range(3)]
            results = [future.result() for future in futures]
        
        # All should succeed
        assert all(status == 200 for status in results)
    
    def test_error_handling_integration(self, test_client):
        """Test error handling across the system"""
        # Test various error scenarios
        test_cases = [
            ({"file": ("test.txt", b"not an image", "text/plain")}, 400),
            ({}, 422),  # No file
            ({"file": ("test.png", b"", "image/png")}, 200 or 400),  # Empty image
        ]
        
        for files, expected_status in test_cases:
            if files:
                response = test_client.post("/predict/", files=files)
            else:
                response = test_client.post("/predict/")
            
            # Verify we get a proper error response
            assert response.status_code == expected_status or response.status_code >= 400
            if response.status_code >= 400:
                assert "detail" in response.json()