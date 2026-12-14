// Configuration
const API_BASE_URL = 'http://localhost:5000';
let currentAnalysisData = null;

// DOM Elements
const uploadBox = document.getElementById('uploadBox');
const fileInput = document.getElementById('fileInput');
const uploadBtn = document.getElementById('uploadBtn');
const uploadSection = document.querySelector('.upload-section');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const downloadBtn = document.getElementById('downloadBtn');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');
const retryBtn = document.getElementById('retryBtn');

// Event Listeners
if (uploadBtn) uploadBtn.addEventListener('click', () => fileInput.click());
if (fileInput) fileInput.addEventListener('change', handleFileSelect);
if (uploadBox) uploadBox.addEventListener('click', () => fileInput.click());
if (uploadBox) uploadBox.addEventListener('dragover', handleDragOver);
if (uploadBox) uploadBox.addEventListener('dragleave', handleDragLeave);
if (uploadBox) uploadBox.addEventListener('drop', handleDrop);
if (downloadBtn) downloadBtn.addEventListener('click', handleDownload);
if (newAnalysisBtn) newAnalysisBtn.addEventListener('click', resetAnalysis);
if (retryBtn) retryBtn.addEventListener('click', resetAnalysis);

function handleFileSelect(event) {
    const files = event.target.files;
    if (files && files.length > 0) {
        analyzeFile(files[0]);
    }
}

function handleDragOver(event) {
    event.preventDefault();
    event.stopPropagation();
    uploadBox.classList.add('dragover');
}

function handleDragLeave(event) {
    event.preventDefault();
    event.stopPropagation();
    uploadBox.classList.remove('dragover');
}

function handleDrop(event) {
    event.preventDefault();
    event.stopPropagation();
    uploadBox.classList.remove('dragover');
    
    const files = event.dataTransfer.files;
    if (files && files.length > 0) {
        analyzeFile(files[0]);
    }
}

async function analyzeFile(file) {
    console.log('File selected:', file.name, file.size, file.type);
    
    if (!file.name.toLowerCase().endsWith('.pdf')) {
        showError('Please upload a PDF file');
        return;
    }

    if (file.size > 50 * 1024 * 1024) {
        showError('File is too large. Maximum 50MB allowed.');
        return;
    }

    showLoading();

    try {
        const formData = new FormData();
        formData.append('file', file);

        console.log('Sending to:', API_BASE_URL + '/analyze');
        
        const response = await fetch(`${API_BASE_URL}/analyze`, {
            method: 'POST',
            body: formData
        });

        console.log('Response status:', response.status);

        const result = await response.json();
        console.log('Response data:', result);

        if (result.status === 'success') {
            currentAnalysisData = result;
            displayResults(result.analysis);
        } else {
            throw new Error(result.error || 'Unknown error occurred');
        }

    } catch (error) {
        console.error('Error:', error);
        showError(error.message || 'Error processing your file. Please try again.');
    }
}

function displayResults(analysis) {
    loadingSection.style.display = 'none';
    errorSection.style.display = 'none';
    resultsSection.style.display = 'block';

    document.getElementById('summaryText').textContent = analysis.summary || 'Analysis complete.';

    displayRiskCategory('hidden_costs', analysis.hidden_costs, 'costItems', 'costCount');
    displayRiskCategory('privacy_risks', analysis.privacy_risks, 'privacyItems', 'privacyCount');
    displayRiskCategory('cancellation_penalties', analysis.cancellation_penalties, 'cancellationItems', 'cancellationCount');
    displayRiskCategory('act_of_god', analysis.act_of_god, 'actOfGodItems', 'actOfGodCount');
}

function displayRiskCategory(category, items, containerId, countId) {
    const container = document.getElementById(containerId);
    const countBadge = document.getElementById(countId);

    if (!items || items.length === 0) {
        container.innerHTML = '<p style="color: #10b981; padding: 20px; text-align: center;">✓ No issues found in this category</p>';
        countBadge.textContent = '0';
        return;
    }

    countBadge.textContent = items.length;
    container.innerHTML = '';

    items.forEach((item) => {
        const template = document.getElementById('riskItemTemplate');
        const clone = template.content.cloneNode(true);

        clone.querySelector('.risk-level').textContent = (item.risk_level || 'HIGH').toUpperCase() + ' RISK';
        clone.querySelector('.risk-level').setAttribute('data-level', (item.risk_level || 'high').toLowerCase());
        clone.querySelector('.quoted-text').textContent = item.text || 'No text provided';
        clone.querySelector('.explanation-text').textContent = item.explanation || 'No explanation available';

        container.appendChild(clone);
    });
}

function handleDownload() {
    if (!currentAnalysisData || !currentAnalysisData.filename) {
        alert('No file to download');
        return;
    }

    const downloadUrl = `${API_BASE_URL}${currentAnalysisData.download_url}`;
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = currentAnalysisData.filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

function showLoading() {
    uploadSection.style.display = 'none';
    loadingSection.style.display = 'block';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
}

function showError(message) {
    uploadSection.style.display = 'none';
    loadingSection.style.display = 'none';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'block';
    
    document.getElementById('errorMessage').textContent = message;
}

function resetAnalysis() {
    fileInput.value = '';
    currentAnalysisData = null;

    uploadSection.style.display = 'block';
    loadingSection.style.display = 'none';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';

    window.scrollTo({ top: 0, behavior: 'smooth' });
}

document.addEventListener('DOMContentLoaded', () => {
    console.log('Page loaded');
    console.log('API Base URL:', API_BASE_URL);
});
