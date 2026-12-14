# AI Legal Auditor - Quick Setup Guide

## ⚡ 5-Minute Setup

### 1. Get Your OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Sign in or create account
3. Click "Create new secret key"
4. Copy the key (it starts with `sk-`)

### 2. Configure Project
```bash
# Edit .env file and paste your key:
OPENAI_API_KEY=sk-...your-key-here...
```

### 3. Install & Start
**Windows:**
```bash
start.bat
```

**Mac/Linux:**
```bash
chmod +x start.sh
./start.sh
```

### 4. Open Browser
```
http://localhost:5000
```

---

## 🎯 Try These Sample Documents

The `datasets/` folder contains sample legal documents to test with:
- `terms_and_conditions.txt` - Website ToS
- `rental_agreement.txt` - Apartment lease

Generate them:
```bash
cd datasets
python sample_documents.py
```

Then upload to the AI Auditor!

---

## 🔧 Troubleshooting

**"API Key not found"**
- Create `.env` file in project root
- Add: `OPENAI_API_KEY=sk-...`

**"ModuleNotFoundError"**
- Run: `pip install -r requirements.txt`

**"Port 5000 already in use"**
- Either stop the other app
- Or edit `app.py` line 155: `port=5001`

**"PDF extraction fails"**
- Ensure PDF is not password-protected
- Try with sample documents first

---

## 📂 File Structure

```
AI-Legal-Auditor/
├── backend/
│   ├── app.py ..................... Main API server
│   ├── pdf_processor.py ........... PDF text extraction
│   ├── legal_analyzer.py .......... OpenAI integration & analysis
│   └── pdf_highlighter.py ......... Red highlighting in PDF
│
├── frontend/
│   ├── index.html ................. Main web interface
│   ├── style.css .................. Beautiful styling
│   └── script.js .................. Upload & results logic
│
├── datasets/
│   └── sample_documents.py ........ Generate sample PDFs
│
├── requirements.txt ............... Python packages
├── .env ........................... Your API key (create this!)
├── README.md ...................... Full documentation
└── start.bat ...................... Windows startup
```

---

## 🚀 How to Use

1. **Upload PDF** - Drag & drop or click to select
2. **AI Analyzes** - GPT-4 identifies risks (30-60 seconds)
3. **See Results** - View highlighted items:
   - 💰 Hidden Costs
   - 🔐 Privacy Risks
   - 🚫 Cancellation Penalties
   - ⚡ Act of God Clauses
4. **Download PDF** - Get highlighted version with red marks

---

## 💡 Tips

- Start with the **sample documents** first
- Works best with English PDFs
- Complex documents may take longer
- **Add your lawyer's review** - AI is helpful, not a lawyer!
- Check **browser console** (F12) if having issues

---

## 🎨 Customization

Want to modify risk categories?

Edit `backend/legal_analyzer.py` line 25-35:
```python
"Modify these categories to search for..."
```

---

## ✅ Verify It Works

```bash
# Test the API
curl http://localhost:5000/health

# Should return:
# {"status":"healthy","message":"AI Legal Auditor API is running"}
```

---

**Need Help?** See README.md for detailed documentation.

**Ready?** Start with: `start.bat` (Windows) or `./start.sh` (Mac/Linux)
