import os
import json
from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from rag_engine import RAGEngine

load_dotenv()

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'outputs')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

API_KEY = os.getenv('OPENAI_API_KEY')
rag_engine = RAGEngine(api_key=API_KEY)

# In-memory document storage for RAG queries
DOCUMENTS_STORE = {}
ACTIVE_DOCUMENT = {'data': None}

def format_file_size(num_bytes: int) -> str:
    for unit in ['B', 'KB', 'MB', 'GB']:
        if num_bytes < 1024.0:
            return f"{num_bytes:.1f} {unit}" if unit != 'B' else f"{num_bytes} B"
        num_bytes /= 1024.0
    return f"{num_bytes:.1f} GB"

print(f"\n{'='*60}")
print("AI LEGAL AUDITOR - Starting")
print(f"{'='*60}")
print(f"BASE_DIR: {BASE_DIR}")
print(f"FRONTEND_DIR: {FRONTEND_DIR}")
print(f"API_KEY_SET: {bool(API_KEY)}")
print(f"{'='*60}\n")

@app.route('/', methods=['GET'])
def serve_index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/<filename>')
def serve_file(filename):
    return send_from_directory(FRONTEND_DIR, filename)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'OK',
        'message': 'AI Legal Auditor is running',
        'api_key': 'configured' if API_KEY else 'NOT SET'
    })

@app.route('/analyze', methods=['POST'])
def analyze_pdf():
    print("\n" + "="*60)
    print("ANALYZE REQUEST")
    print("="*60)
    
    try:
        if 'file' not in request.files:
            print("ERROR: No file in request.files")
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        file_bytes = file.read()
        filesize_str = format_file_size(len(file_bytes))
        print(f"File: {file.filename}, Size: {filesize_str}")
        file.seek(0)
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        original_filename = file.filename
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        print(f"Saved to: {filepath}")
        
        from pdf_processor import PDFProcessor
        from legal_analyzer import LegalAnalyzer
        from pdf_highlighter import PDFHighlighter
        
        pdf_processor = PDFProcessor()
        analyzer = LegalAnalyzer(api_key=API_KEY)
        highlighter = PDFHighlighter()
        
        print("Extracting text...")
        text, pages = pdf_processor.extract_text_from_pdf(filepath)
        print(f"Extracted: {len(text)} chars")
        
        if not text or len(text) < 5:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': 'Could not extract text from PDF'}), 400
        
        print("Analyzing...")
        analysis = analyzer.analyze_text(text)
        chunks = rag_engine.chunk_text(text)
        
        print("Creating highlighted PDF...")
        output_file = f"audited_{filename}"
        output_path = os.path.join(OUTPUT_FOLDER, output_file)
        
        highlights = {
            'hidden_costs': analysis.get('hidden_costs', []),
            'privacy_risks': analysis.get('privacy_risks', []),
            'cancellation_penalties': analysis.get('cancellation_penalties', []),
            'act_of_god': analysis.get('act_of_god', [])
        }
        
        highlighter.highlight_pdf(filepath, output_path, highlights)
        
        if os.path.exists(filepath):
            os.remove(filepath)

        doc_record = {
            'id': filename,
            'filename': original_filename,
            'filesize': filesize_str,
            'text': text,
            'chunks': chunks,
            'analysis': analysis,
            'download_url': f'/download/{output_file}'
        }
        DOCUMENTS_STORE[filename] = doc_record
        ACTIVE_DOCUMENT['data'] = doc_record
        
        result = {
            'status': 'success',
            'doc_id': filename,
            'filename': original_filename,
            'filesize': filesize_str,
            'download_url': f'/download/{output_file}',
            'analysis': {
                'hidden_costs': analysis.get('hidden_costs', []),
                'privacy_risks': analysis.get('privacy_risks', []),
                'cancellation_penalties': analysis.get('cancellation_penalties', []),
                'act_of_god': analysis.get('act_of_god', []),
                'summary': analysis.get('summary', 'Analysis complete')
            }
        }
        
        print("SUCCESS")
        print("="*60 + "\n")
        return jsonify(result), 200
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'type': type(e).__name__}), 500

@app.route('/ask', methods=['POST'])
@app.route('/chat', methods=['POST'])
def ask_question():
    try:
        data = request.get_json(force=True, silent=True) or {}
        question = data.get('question', '').strip()
        doc_id = data.get('doc_id')

        if not question:
            return jsonify({'error': 'No question provided'}), 400

        doc = DOCUMENTS_STORE.get(doc_id) if doc_id else ACTIVE_DOCUMENT.get('data')
        if not doc or not doc.get('text'):
            return jsonify({'error': 'No document uploaded yet. Please upload a PDF first.'}), 400

        print(f"\n[RAG Chat] Query: {question}")
        answer = rag_engine.answer_question(
            query=question,
            document_text=doc['text'],
            chunks=doc.get('chunks')
        )
        print(f"[RAG Chat] Generated answer: {len(answer)} chars")

        return jsonify({
            'status': 'success',
            'answer': answer,
            'doc_id': doc.get('id'),
            'filename': doc.get('filename')
        }), 200
    except Exception as e:
        print(f"Error in ask_question: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/active_document', methods=['GET'])
def get_active_document():
    doc = ACTIVE_DOCUMENT.get('data')
    if not doc:
        return jsonify({'active': False})
    return jsonify({
        'active': True,
        'doc_id': doc.get('id'),
        'filename': doc.get('filename'),
        'filesize': doc.get('filesize'),
        'download_url': doc.get('download_url')
    })

@app.route('/download/<filename>', methods=['GET'])
def download_pdf(filename):
    try:
        path = os.path.join(OUTPUT_FOLDER, secure_filename(filename))
        if not os.path.exists(path):
            return jsonify({'error': 'File not found'}), 404
        return send_file(path, as_attachment=True, mimetype='application/pdf')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\nStarting Flask on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
