// Main application class for TB Classifier frontend
class TBClassifierApp {
    constructor() {
        this.initializeEventListeners();
        this.selectedFile = null;
        this.modelLoaded = false;
    }

    initializeEventListeners() {
        const uploadArea = document.getElementById('uploadArea');
        const fileInput = document.getElementById('fileInput');
        const predictBtn = document.getElementById('predictBtn');

        // Click to upload
        uploadArea.addEventListener('click', () => fileInput.click());
        
        // Drag and drop event handlers
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });

        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });

        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            if (e.dataTransfer.files.length) {
                this.handleFileSelect(e.dataTransfer.files[0]);
            }
        });

        // File input change handler
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length) {
                this.handleFileSelect(e.target.files[0]);
            }
        });

        // Predict button handler
        predictBtn.addEventListener('click', () => this.predict());

        // Check API health on page load
        this.checkAPIHealth();
    }

    handleFileSelect(file) {
        // Validate file type
        const validTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/tif'];
        if (!validTypes.includes(file.type)) {
            this.showError('Please select a valid image file (JPG, JPEG, PNG, TIF)');
            return;
        }

        // Validate file size (max 10MB)
        if (file.size > 10 * 1024 * 1024) {
            this.showError('File size too large. Please select an image under 10MB.');
            return;
        }

        this.selectedFile = file;
        this.displayPreview(file);
        document.getElementById('predictBtn').disabled = false;
    }

    displayPreview(file) {
        const reader = new FileReader();
        const previewDiv = document.getElementById('imagePreview');
        const resultSection = document.getElementById('resultSection');
        
        reader.onload = (e) => {
            previewDiv.innerHTML = `<img src="${e.target.result}" alt="X-ray Preview">`;
        };
        
        reader.readAsDataURL(file);
        resultSection.style.display = 'block';
        
        // Reset previous results
        this.resetResults();
    }

    async checkAPIHealth() {
        try {
            const response = await fetch('/health');
            const data = await response.json();
            this.modelLoaded = data.model_loaded;
        } catch (error) {
            console.error('Health check failed:', error);
        }
    }

    async predict() {
        if (!this.selectedFile) return;

        const predictBtn = document.getElementById('predictBtn');
        const originalText = predictBtn.textContent;
        
        // Show loading state
        predictBtn.disabled = true;
        predictBtn.textContent = 'Analyzing...';
        this.showLoading(true);

        try {
            const formData = new FormData();
            formData.append('file', this.selectedFile);

            const response = await fetch('/predict/', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Prediction failed');
            }

            const result = await response.json();
            this.displayResult(result);

        } catch (error) {
            console.error('Prediction error:', error);
            this.showError(`Error: ${error.message}`);
        } finally {
            // Reset button state
            predictBtn.disabled = false;
            predictBtn.textContent = originalText;
            this.showLoading(false);
        }
    }

    displayResult(result) {
        const resultDiv = document.getElementById('predictionResult');
        const confidenceBar = document.getElementById('confidenceBar');
        
        const confidence = result.confidence;
        const isTB = result.result === 'Tuberculosis';
        
        resultDiv.innerHTML = `
            <div class="result-header ${isTB ? 'tb-result' : 'normal-result'}">
                <h3>${isTB ? '🦠 Tuberculosis Detected' : '✅ Normal'}</h3>
                <p class="confidence-score">Confidence: <strong>${confidence}%</strong></p>
            </div>
            <div class="result-details">
                <p><strong>File:</strong> ${result.filename}</p>
                <p><strong>Result:</strong> <span class="${isTB ? 'tb-text' : 'normal-text'}">${result.result}</span></p>
            </div>
        `;

        confidenceBar.innerHTML = `
            <div class="confidence-meter">
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: ${confidence}%"></div>
                </div>
                <div class="confidence-value">${confidence}% confidence</div>
            </div>
        `;
    }

    showLoading(show) {
        const loadingDiv = document.getElementById('loadingIndicator');
        if (loadingDiv) {
            loadingDiv.style.display = show ? 'block' : 'none';
        }
    }

    showError(message) {
        const errorDiv = document.getElementById('errorMessage');
        if (errorDiv) {
            errorDiv.innerHTML = `
                <div class="error-message">
                    <span>⚠️</span>
                    <span>${message}</span>
                </div>
            `;
            errorDiv.style.display = 'block';
        }
    }

    resetResults() {
        const resultDiv = document.getElementById('predictionResult');
        const confidenceBar = document.getElementById('confidenceBar');
        const errorDiv = document.getElementById('errorMessage');
        
        if (resultDiv) resultDiv.innerHTML = '';
        if (confidenceBar) confidenceBar.innerHTML = '';
        if (errorDiv) errorDiv.style.display = 'none';
    }
}

// Initialize app when page loads
document.addEventListener('DOMContentLoaded', () => {
    new TBClassifierApp();
});