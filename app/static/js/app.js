// app/static/js/app.js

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
        const fileInfo = document.getElementById('fileInfo');

        // Click to upload
        uploadArea.addEventListener('click', () => fileInput.click());
        
        // Drag and drop events
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
            this.updateFileInfo('Drop your X-ray image here...');
        });

        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
            this.updateFileInfo('Drag & drop or click to upload');
        });

        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            if (e.dataTransfer.files.length) {
                this.handleFileSelect(e.dataTransfer.files[0]);
            }
        });

        // File input change
        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length) {
                this.handleFileSelect(e.target.files[0]);
            }
        });

        // Predict button
        predictBtn.addEventListener('click', () => this.predict());

        // Check API health on load
        this.checkAPIHealth();
    }

    updateFileInfo(message) {
        const fileInfo = document.getElementById('fileInfo');
        if (fileInfo) {
            fileInfo.textContent = message;
        }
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
        this.updateFileInfo(`Selected: ${file.name} (${this.formatFileSize(file.size)})`);
    }

    formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }

    displayPreview(file) {
        const reader = new FileReader();
        const previewDiv = document.getElementById('imagePreview');
        const resultSection = document.getElementById('resultSection');
        
        reader.onload = (e) => {
            previewDiv.innerHTML = `
                <div class="image-container">
                    <img src="${e.target.result}" alt="X-ray Preview">
                    <div class="image-overlay">
                        <span class="file-name">${file.name}</span>
                        <span class="file-size">${this.formatFileSize(file.size)}</span>
                    </div>
                </div>
            `;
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
            
            const statusIndicator = document.getElementById('apiStatus');
            if (statusIndicator) {
                statusIndicator.className = this.modelLoaded ? 'status-healthy' : 'status-error';
                statusIndicator.textContent = this.modelLoaded ? 'API Ready' : 'API Not Ready';
            }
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
        const confidenceLevel = this.getConfidenceLevel(confidence);
        
        resultDiv.innerHTML = `
            <div class="result-header ${isTB ? 'tb-result' : 'normal-result'}">
                <h3>${isTB ? '🦠 Tuberculosis Detected' : '✅ Normal'}</h3>
                <p class="confidence-score">Confidence: <strong>${confidence}%</strong></p>
            </div>
            <div class="result-details">
                <p><strong>File:</strong> ${result.filename}</p>
                <p><strong>Result:</strong> <span class="${isTB ? 'tb-text' : 'normal-text'}">${result.class}</span></p>
                <p><strong>Confidence Level:</strong> <span class="confidence-${confidenceLevel}">${confidenceLevel.toUpperCase()}</span></p>
            </div>
        `;

        confidenceBar.innerHTML = `
            <div class="confidence-meter">
                <div class="confidence-labels">
                    <span>0%</span>
                    <span>50%</span>
                    <span>100%</span>
                </div>
                <div class="confidence-bar">
                    <div class="confidence-fill ${confidenceLevel}" 
                         style="width: ${confidence}%" 
                         data-confidence="${confidence}%">
                    </div>
                </div>
                <div class="confidence-value">${confidence}% confident</div>
            </div>
        `;

        // Add medical disclaimer
        this.showMedicalDisclaimer(isTB);
    }

    getConfidenceLevel(confidence) {
        if (confidence >= 90) return 'high';
        if (confidence >= 70) return 'medium';
        return 'low';
    }

    showMedicalDisclaimer(isTB) {
        const disclaimerDiv = document.getElementById('medicalDisclaimer');
        if (disclaimerDiv) {
            disclaimerDiv.innerHTML = `
                <div class="disclaimer ${isTB ? 'warning' : 'info'}">
                    <h4>🩺 Important Medical Disclaimer</h4>
                    <p>This AI prediction is for <strong>research and educational purposes only</strong>. 
                    ${isTB ? 
                        'Please consult a qualified healthcare professional for proper diagnosis and treatment.' : 
                        'No AI system can replace professional medical diagnosis. Always consult a radiologist.'
                    }</p>
                </div>
            `;
            disclaimerDiv.style.display = 'block';
        }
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
            
            // Auto-hide after 5 seconds
            setTimeout(() => {
                errorDiv.style.display = 'none';
            }, 5000);
        }
    }

    resetResults() {
        const resultDiv = document.getElementById('predictionResult');
        const confidenceBar = document.getElementById('confidenceBar');
        const errorDiv = document.getElementById('errorMessage');
        const disclaimerDiv = document.getElementById('medicalDisclaimer');
        
        if (resultDiv) resultDiv.innerHTML = '';
        if (confidenceBar) confidenceBar.innerHTML = '';
        if (errorDiv) errorDiv.style.display = 'none';
        if (disclaimerDiv) disclaimerDiv.style.display = 'none';
    }
}

// Additional utility functions
const Utility = {
    // Format confidence percentage with color coding
    formatConfidence: (confidence) => {
        if (confidence >= 90) return `<span class="high-confidence">${confidence}%</span>`;
        if (confidence >= 70) return `<span class="medium-confidence">${confidence}%</span>`;
        return `<span class="low-confidence">${confidence}%</span>`;
    },

    // Download results as text file
    downloadResults: (result) => {
        const content = `
TB Chest X-Ray Analysis Report
==============================
File: ${result.filename}
Prediction: ${result.class}
Confidence: ${result.confidence}%
Date: ${new Date().toLocaleString()}

Disclaimer: This report is for educational purposes only.
Consult a healthcare professional for medical diagnosis.
        `;
        
        const blob = new Blob([content], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `tb_analysis_${Date.now()}.txt`;
        a.click();
        URL.revokeObjectURL(url);
    }
};

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TBClassifierApp();
});

// Add some global error handling
window.addEventListener('error', (event) => {
    console.error('Global error:', event.error);
});