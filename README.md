# AI Legal Auditor

**Your Personal AI Assistant for Understanding Legal Documents**

Upload your legal PDFs - Terms & Conditions, Rental Agreements, Privacy Policies, etc. - and get instant analysis highlighting the hidden risks in bright red with simple explanations.

## 🎯 What It Does

- **Analyzes Legal PDFs** with AI-powered technology
- **Highlights 4 Critical Risk Areas**:
  - 💰 **Hidden Costs** - Extra fees, charges, penalties
  - 🔐 **Privacy Risks** - Data usage, sharing, security concerns
  - 🚫 **Cancellation Penalties** - Termination fees, refund restrictions
  - ⚡ **Act of God Clauses** - Force majeure and liability exclusions
  
- **Explains Everything Simply** - Uses 5th-grade English, not legal jargon
- **Returns Highlighted PDF** - Download your document with risks marked in red

## 📋 Project Structure

```
AI-Legal-Auditor/
├── backend/              # Flask API server
│   ├── app.py           # Main Flask application
│   ├── pdf_processor.py # PDF extraction and processing
│   ├── legal_analyzer.py # OpenAI-powered risk analysis
│   └── pdf_highlighter.py # PDF highlighting and annotation
├── frontend/            # Web interface
│   ├── index.html       # Main UI
│   ├── style.css        # Styling
│   └── script.js        # Frontend logic
├── datasets/            # Sample legal documents
├── utils/               # Helper utilities
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API Key (GPT-4)
- Node.js (optional, for frontend testing)

### Installation

1. **Clone or open the project**
   ```bash
   cd AI-Legal-Auditor
   ```

2. **Set up OpenAI API Key**
   ```bash
   # Copy the example file
   copy .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=sk-...your-key-here...
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create required directories**
   ```bash
   mkdir uploads
   mkdir outputs
   ```

### Running the Application

#### Option A: Run Backend Only (Recommended for Testing)

```bash
# From the project root, run the Flask app
cd backend
python app.py
```

The API will start at `http://localhost:5000`

#### Option B: Run with Frontend

1. **Start the Flask backend** (in one terminal):
   ```bash
   cd backend
   python app.py
   ```

2. **Open frontend** (in another terminal):
   ```bash
   # Option 1: Simple HTTP server
   cd frontend
   python -m http.server 8000
   
   # Then open browser to http://localhost:8000
   ```

## 🔌 API Endpoints

### POST /analyze
Upload and analyze a PDF

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `file` (PDF file)

**Response:**
```json
{
  "status": "success",
  "filename": "audited_document.pdf",
  "download_url": "/download/audited_document.pdf",
  "analysis": {
    "hidden_costs": [
      {
        "text": "Annual service fee of $99",
        "explanation": "Every year, you have to pay $99 extra...",
        "risk_level": "High"
      }
    ],
    "privacy_risks": [...],
    "cancellation_penalties": [...],
    "act_of_god": [...],
    "summary": "This agreement has 5 major risks..."
  }
}
```

### GET /download/:filename
Download the analyzed PDF with red highlights

### GET /health
Health check endpoint

## 🛠️ How It Works

1. **PDF Upload**: User uploads a legal PDF
2. **Text Extraction**: App extracts text from PDF using PyMuPDF
3. **AI Analysis**: Sends text to GPT-4 with specific instructions
4. **Risk Identification**: GPT-4 identifies and explains risks
5. **PDF Highlighting**: Adds red highlights to risky text
6. **Download**: User downloads annotated PDF

## 📝 Features

- ✅ Drag-and-drop PDF upload
- ✅ Real-time AI analysis
- ✅ Bright red highlighting for easy scanning
- ✅ Simple English explanations
- ✅ Risk level indicators (High/Medium/Low)
- ✅ PDF download with annotations
- ✅ Responsive web interface
- ✅ Secure file handling

## 🔒 Security & Privacy

- Files are temporarily stored and deleted after processing
- No persistent storage of documents
- API key is stored locally in .env (not pushed to git)
- All communication uses standard HTTP/HTTPS
- For production: Implement HTTPS and additional security measures

## 📦 Dependencies

- **Flask**: Web framework
- **Transformers** (Hugging Face): NLP capabilities
- **OpenAI**: GPT-4 API for text analysis
- **PyMuPDF (fitz)**: PDF text extraction
- **PyPDF2**: PDF manipulation
- **ReportLab**: PDF generation
- **python-dotenv**: Environment variable management

## 🔑 Environment Variables

Create a `.env` file with:

```
OPENAI_API_KEY=sk-...your-api-key...
FLASK_ENV=development
FLASK_DEBUG=True
```

## 📊 Sample Analysis Output

For a rental agreement, the system identifies:

**Hidden Costs (💰)**
- Late payment fees: $50 per day
- Cleaning fee: $300
- Damage deposit: $500 non-refundable

**Privacy Risks (🔐)**
- Tenant information shared with 3rd-party services
- Phone number and email used for marketing
- Credit report data retained indefinitely

**Cancellation Penalties (🚫)**
- Early termination: $1000 penalty
- No refunds on deposits
- 60-day notice required

**Act of God Clauses (⚡)**
- Landlord not liable for natural disasters
- Tenant still responsible for rent during emergencies

## 🛡️ Risk Categories Explained

### Hidden Costs
Unexpected charges beyond the main contract price - annual fees, processing fees, late penalties, etc.

### Privacy Risks
How your personal data is used, shared, or stored - includes data selling, tracking, retention policies.

### Cancellation Penalties
Costs and restrictions if you want to exit the agreement early.

### Act of God Clauses
Legal protection from unforeseen circumstances - natural disasters, pandemics, wars.

## 🚨 Limitations

- Best with English-language documents
- Complex multi-page documents may need chunking
- AI analysis is advisory, not a substitute for lawyer review
- PDF quality affects text extraction accuracy
- Some PDFs with images/scans may not extract well

## 📈 Future Enhancements

- [ ] Multi-language support
- [ ] Custom risk category definitions
- [ ] Comparison tool for multiple documents
- [ ] Export to Excel/Word
- [ ] History of analyzed documents
- [ ] User accounts and document library
- [ ] Real-time collaboration
- [ ] Mobile app
- [ ] Document signing integration

## 🤝 Contributing

Feel free to fork and submit pull requests for improvements.

## 📄 License

MIT License - Feel free to use for personal and commercial projects.

## 💬 Support

For issues or questions:
1. Check the README.md (this file)
2. Review Error Messages in the UI
3. Check logs in the terminal running Flask
4. Ensure OpenAI API key is valid
5. Verify PDF file is not corrupted

## ⚠️ Disclaimer

This tool is an AI assistant to help you understand legal documents better. It is NOT a substitute for professional legal advice. Always consult with a qualified attorney before signing important documents.

---

**Made with ❤️ to make legal documents more accessible to everyone**

Last Updated: February 2026
