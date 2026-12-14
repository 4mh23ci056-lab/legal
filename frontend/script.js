// AI Legal Documents Analyzer - Frontend Controller
document.addEventListener('DOMContentLoaded', () => {
    // API Configuration
    const API_BASE_URL = window.location.origin;

    // State
    let currentDoc = null;
    let isRequestInProgress = false;

    // DOM Elements - Navigation & Views
    const tabHome = document.getElementById('tabHome');
    const tabChat = document.getElementById('tabChat');
    const tabAbout = document.getElementById('tabAbout');
    const navLogo = document.getElementById('navLogo');

    const viewHome = document.getElementById('viewHome');
    const viewUpload = document.getElementById('viewUpload');
    const viewChat = document.getElementById('viewChat');
    const viewAbout = document.getElementById('viewAbout');

    // Home View Elements
    const btnHomeUpload = document.getElementById('btnHomeUpload');

    // Upload View Elements
    const uploadDropzone = document.getElementById('uploadDropzone');
    const fileInput = document.getElementById('fileInput');
    const btnBrowse = document.getElementById('btnBrowse');
    const uploadedFileCard = document.getElementById('uploadedFileCard');
    const uploadedFileName = document.getElementById('uploadedFileName');
    const uploadedFileSize = document.getElementById('uploadedFileSize');
    const processingState = document.getElementById('processingState');
    const processingStatusText = document.getElementById('processingStatusText');
    const uploadActions = document.getElementById('uploadActions');
    const btnProceedToChat = document.getElementById('btnProceedToChat');
    const btnViewAudit = document.getElementById('btnViewAudit');
    const uploadErrorBanner = document.getElementById('uploadErrorBanner');
    const uploadErrorMessage = document.getElementById('uploadErrorMessage');

    // Chat View Elements
    const chatActiveDocName = document.getElementById('chatActiveDocName');
    const chatDocStatusDot = document.getElementById('chatDocStatusDot');
    const btnAuditFromChat = document.getElementById('btnAuditFromChat');
    const btnChangeDoc = document.getElementById('btnChangeDoc');
    const chatMessages = document.getElementById('chatMessages');
    const chatWelcomeBox = document.getElementById('chatWelcomeBox');
    const chatInput = document.getElementById('chatInput');
    const btnSendMessage = document.getElementById('btnSendMessage');

    // About View Elements
    const btnAboutGoHome = document.getElementById('btnAboutGoHome');

    // Audit Modal Elements
    const auditModal = document.getElementById('auditModal');
    const btnCloseAudit = document.getElementById('btnCloseAudit');
    const auditSummaryText = document.getElementById('auditSummaryText');
    const auditDownloadBtn = document.getElementById('auditDownloadBtn');
    const countCosts = document.getElementById('countCosts');
    const countPrivacy = document.getElementById('countPrivacy');
    const countCancel = document.getElementById('countCancel');
    const countGod = document.getElementById('countGod');
    const listCosts = document.getElementById('listCosts');
    const listPrivacy = document.getElementById('listPrivacy');
    const listCancel = document.getElementById('listCancel');
    const listGod = document.getElementById('listGod');

    // =========================================================
    // NAVIGATION CONTROLLER
    // =========================================================
    function switchView(targetView, activeTab = null) {
        // Hide all views
        [viewHome, viewUpload, viewChat, viewAbout].forEach(v => v.classList.remove('active'));
        // Remove active from nav links
        [tabHome, tabChat, tabAbout].forEach(t => t.classList.remove('active'));

        // Activate view
        targetView.classList.add('active');

        // Set active tab if applicable
        if (activeTab) {
            activeTab.classList.add('active');
        } else if (targetView === viewHome) {
            tabHome.classList.add('active');
        } else if (targetView === viewChat) {
            tabChat.classList.add('active');
        } else if (targetView === viewAbout) {
            tabAbout.classList.add('active');
        } else if (targetView === viewUpload) {
            // Document upload is part of the Home/Upload flow
            tabHome.classList.add('active');
        }
    }

    tabHome.addEventListener('click', () => switchView(viewHome, tabHome));
    tabChat.addEventListener('click', () => switchView(viewChat, tabChat));
    tabAbout.addEventListener('click', () => switchView(viewAbout, tabAbout));
    navLogo.addEventListener('click', () => switchView(viewHome, tabHome));
    btnHomeUpload.addEventListener('click', () => switchView(viewUpload, tabHome));
    btnAboutGoHome.addEventListener('click', () => switchView(viewUpload, tabHome));
    btnChangeDoc.addEventListener('click', () => switchView(viewUpload, tabHome));

    // =========================================================
    // FILE UPLOAD CONTROLLER
    // =========================================================
    uploadDropzone.addEventListener('click', () => fileInput.click());
    btnBrowse.addEventListener('click', (e) => {
        e.stopPropagation();
        fileInput.click();
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files && e.target.files.length > 0) {
            handleFileUpload(e.target.files[0]);
        }
    });

    // Drag and drop handlers
    uploadDropzone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadDropzone.classList.add('dragover');
    });

    uploadDropzone.addEventListener('dragleave', (e) => {
        e.preventDefault();
        uploadDropzone.classList.remove('dragover');
    });

    uploadDropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadDropzone.classList.remove('dragover');
        if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
            handleFileUpload(e.dataTransfer.files[0]);
        }
    });

    function formatBytes(bytes) {
        if (!bytes || bytes === 0) return '0 B';
        const k = 1024;
        const sizes = ['B', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
    }

    async function handleFileUpload(file) {
        if (!file.name.toLowerCase().endsWith('.pdf')) {
            showUploadError('Please select a valid PDF file.');
            return;
        }

        hideUploadError();

        // Update UI with file card
        uploadedFileName.textContent = file.name;
        uploadedFileSize.textContent = formatBytes(file.size);
        uploadedFileCard.style.display = 'flex';
        uploadActions.style.display = 'none';

        // Show processing state
        processingState.style.display = 'flex';
        processingStatusText.textContent = 'Analyzing and indexing legal document...';

        try {
            const formData = new FormData();
            formData.append('file', file);

            const res = await fetch(`${API_BASE_URL}/analyze`, {
                method: 'POST',
                body: formData
            });

            if (!res.ok) {
                const errData = await res.json().catch(() => ({}));
                throw new Error(errData.error || `Server responded with status ${res.status}`);
            }

            const data = await res.json();
            if (data.status === 'success') {
                currentDoc = data;

                // Update UI state
                processingState.style.display = 'none';
                uploadActions.style.display = 'flex';

                // Update Chat state
                chatActiveDocName.textContent = data.filename || file.name;
                chatDocStatusDot.style.display = 'inline-block';
                btnAuditFromChat.style.display = 'inline-block';

                // Populate risk audit
                populateRiskAudit(data);

                // Auto-prompt in chat after upload
                prepareChatForDocument(data);
            } else {
                throw new Error(data.error || 'Failed to analyze document.');
            }
        } catch (err) {
            console.error('Upload error:', err);
            processingState.style.display = 'none';
            showUploadError(err.message || 'Error uploading document. Please try again.');
        }
    }

    function showUploadError(msg) {
        uploadErrorMessage.textContent = msg;
        uploadErrorBanner.style.display = 'block';
    }

    function hideUploadError() {
        uploadErrorBanner.style.display = 'none';
    }

    btnProceedToChat.addEventListener('click', () => {
        switchView(viewChat, tabChat);
    });

    btnViewAudit.addEventListener('click', () => {
        openAuditModal();
    });

    btnAuditFromChat.addEventListener('click', () => {
        openAuditModal();
    });

    // =========================================================
    // CHAT CONTROLLER (RAG Q&A)
    // =========================================================
    function prepareChatForDocument(doc) {
        // Clear previous conversation except welcome prompt
        chatMessages.innerHTML = '';

        // Add an introductory bot card
        const introHtml = `
            <p><strong>I have analyzed "${escapeHtml(doc.filename)}".</strong></p>
            <p>You can ask any questions regarding obligations, hidden charges, privacy clauses, or termination penalties.</p>
        `;
        appendBotMessage(introHtml);
    }

    // Suggested prompt chips
    document.addEventListener('click', (e) => {
        const chip = e.target.closest('.prompt-chip');
        if (chip) {
            const query = chip.getAttribute('data-query');
            if (query) {
                submitQuery(query);
            }
        }
    });

    btnSendMessage.addEventListener('click', () => {
        const query = chatInput.value.trim();
        if (query) {
            submitQuery(query);
        }
    });

    chatInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            const query = chatInput.value.trim();
            if (query) {
                submitQuery(query);
            }
        }
    });

    async function submitQuery(query) {
        if (isRequestInProgress) return;

        // Ensure we are in chat view
        switchView(viewChat, tabChat);

        // Hide welcome banner if present
        if (chatWelcomeBox) {
            chatWelcomeBox.style.display = 'none';
        }

        // Append User Message
        appendUserMessage(query);
        chatInput.value = '';

        // Append Bot Retrieving Indicator (Panel 3 in screenshot)
        const loadingRow = appendRetrievingIndicator();
        isRequestInProgress = true;
        btnSendMessage.disabled = true;

        try {
            const res = await fetch(`${API_BASE_URL}/ask`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    question: query,
                    doc_id: currentDoc ? currentDoc.doc_id : null
                })
            });

            const data = await res.json().catch(() => ({}));
            loadingRow.remove();

            if (res.ok && data.status === 'success') {
                appendBotMessage(formatBotResponse(data.answer));
            } else {
                const errMsg = data.error || 'Unable to generate an answer. Please verify a document is uploaded.';
                appendBotMessage(`<p class="error-text" style="color: #ef4444;">${escapeHtml(errMsg)}</p>`);
            }
        } catch (err) {
            console.error('Chat error:', err);
            loadingRow.remove();
            appendBotMessage(`<p class="error-text" style="color: #ef4444;">Connection error. Please ensure the backend server is running.</p>`);
        } finally {
            isRequestInProgress = false;
            btnSendMessage.disabled = false;
            chatInput.focus();
        }
    }

    function appendUserMessage(text) {
        const row = document.createElement('div');
        row.className = 'chat-row user-row';
        row.innerHTML = `
            <div class="user-bubble">${escapeHtml(text)}</div>
            <div class="user-avatar-icon" title="User">
                <svg viewBox="0 0 24 24" fill="currentColor">
                    <path d="M12 12c2.7 0 4.8-2.1 4.8-4.8S14.7 2.4 12 2.4 7.2 4.5 7.2 7.2 9.3 12 12 12zm0 2.4c-3.2 0-9.6 1.6-9.6 4.8v2.4h19.2v-2.4c0-3.2-6.4-4.8-9.6-4.8z"/>
                </svg>
            </div>
        `;
        chatMessages.appendChild(row);
        scrollToBottom();
    }

    function appendRetrievingIndicator() {
        const row = document.createElement('div');
        row.className = 'chat-row bot-row retrieving-row';
        row.innerHTML = `
            <div class="bot-avatar-icon" title="AI Assistant">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="11" width="18" height="10" rx="2"></rect>
                    <circle cx="12" cy="5" r="2"></circle>
                    <path d="M12 7v4"></path>
                    <line x1="8" y1="16" x2="8" y2="16"></line>
                    <line x1="16" y1="16" x2="16" y2="16"></line>
                </svg>
            </div>
            <div class="retrieving-bubble">
                <div class="pulse-spinner"></div>
                <span>Retrieving relevant information...</span>
            </div>
        `;
        chatMessages.appendChild(row);
        scrollToBottom();
        return row;
    }

    function appendBotMessage(formattedHtml) {
        const row = document.createElement('div');
        row.className = 'chat-row bot-row';
        row.innerHTML = `
            <div class="bot-avatar-icon" title="AI Assistant">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="11" width="18" height="10" rx="2"></rect>
                    <circle cx="12" cy="5" r="2"></circle>
                    <path d="M12 7v4"></path>
                    <line x1="8" y1="16" x2="8" y2="16"></line>
                    <line x1="16" y1="16" x2="16" y2="16"></line>
                </svg>
            </div>
            <div class="bot-bubble">${formattedHtml}</div>
        `;
        chatMessages.appendChild(row);
        scrollToBottom();
    }

    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Markdown-like formatter for bot legal responses
    function formatBotResponse(text) {
        if (!text) return '';

        // If already structured HTML
        if (text.startsWith('<')) return text;

        let formatted = escapeHtml(text);

        // Bold text **word**
        formatted = formatted.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');

        // Headers ### Title
        formatted = formatted.replace(/^###\s+(.*$)/gim, '<strong class="header-tag">$1</strong>');
        formatted = formatted.replace(/^##\s+(.*$)/gim, '<strong class="header-tag">$1</strong>');

        // Numbered list items 1. Item
        const lines = formatted.split('\n');
        let inList = false;
        let listType = null;
        let resultLines = [];

        for (let line of lines) {
            const trimmed = line.trim();
            const numMatch = trimmed.match(/^(\d+)\.\s+(.*)/);
            const bulletMatch = trimmed.match(/^[\*\-]\s+(.*)/);

            if (numMatch) {
                if (!inList || listType !== 'ol') {
                    if (inList) resultLines.push(`</${listType}>`);
                    resultLines.push('<ol>');
                    inList = true;
                    listType = 'ol';
                }
                resultLines.push(`<li>${numMatch[2]}</li>`);
            } else if (bulletMatch) {
                if (!inList || listType !== 'ul') {
                    if (inList) resultLines.push(`</${listType}>`);
                    resultLines.push('<ul>');
                    inList = true;
                    listType = 'ul';
                }
                resultLines.push(`<li>${bulletMatch[1]}</li>`);
            } else {
                if (inList) {
                    resultLines.push(`</${listType}>`);
                    inList = false;
                    listType = null;
                }
                if (trimmed.length > 0) {
                    resultLines.push(`<p>${line}</p>`);
                }
            }
        }

        if (inList) {
            resultLines.push(`</${listType}>`);
        }

        return resultLines.join('\n');
    }

    function escapeHtml(str) {
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    }

    // =========================================================
    // RISK AUDIT MODAL CONTROLLER
    // =========================================================
    function populateRiskAudit(data) {
        if (!data || !data.analysis) return;
        const analysis = data.analysis;

        auditSummaryText.textContent = analysis.summary || 'Document audited successfully.';
        if (data.download_url) {
            auditDownloadBtn.href = `${API_BASE_URL}${data.download_url}`;
            auditDownloadBtn.style.display = 'inline-flex';
        }

        renderRiskList(listCosts, countCosts, analysis.hidden_costs);
        renderRiskList(listPrivacy, countPrivacy, analysis.privacy_risks);
        renderRiskList(listCancel, countCancel, analysis.cancellation_penalties);
        renderRiskList(listGod, countGod, analysis.act_of_god);
    }

    function renderRiskList(container, countElem, items) {
        container.innerHTML = '';
        const list = items || [];
        countElem.textContent = list.length;

        if (list.length === 0) {
            container.innerHTML = '<p style="color: #94a3b8; font-style: italic;">No high risks detected in this section.</p>';
            return;
        }

        list.forEach(item => {
            const box = document.createElement('div');
            box.className = 'risk-item-box';
            box.innerHTML = `
                <p><strong>"${escapeHtml(item.text)}"</strong></p>
                <small>${escapeHtml(item.explanation || '')}</small>
            `;
            container.appendChild(box);
        });
    }

    function openAuditModal() {
        auditModal.style.display = 'flex';
    }

    function closeAuditModal() {
        auditModal.style.display = 'none';
    }

    btnCloseAudit.addEventListener('click', closeAuditModal);
    auditModal.addEventListener('click', (e) => {
        if (e.target === auditModal) closeAuditModal();
    });

    // Initial check for active document on server
    async function checkActiveDoc() {
        try {
            const res = await fetch(`${API_BASE_URL}/active_document`);
            if (res.ok) {
                const data = await res.json();
                if (data.active) {
                    currentDoc = {
                        doc_id: data.doc_id,
                        filename: data.filename,
                        filesize: data.filesize,
                        download_url: data.download_url
                    };
                    chatActiveDocName.textContent = data.filename;
                    chatDocStatusDot.style.display = 'inline-block';
                    btnAuditFromChat.style.display = 'inline-block';
                }
            }
        } catch (e) {
            // Ignore on initial load
        }
    }

    checkActiveDoc();
});
