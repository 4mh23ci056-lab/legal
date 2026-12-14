@echo off
cd /d c:\Users\sushm\AI-Legal-Auditor

echo Installing Python packages...
"C:\Users\sushm\AppData\Local\Programs\Python\Python311\python.exe" -m pip install flask flask-cors python-dotenv openai PyPDF2 pymupdf reportlab requests python-multipart

echo.
echo ========================================
echo Starting Flask Server...
echo ========================================
echo.
echo Open your browser to: http://localhost:5000
echo.

cd /d c:\Users\sushm\AI-Legal-Auditor\backend
"C:\Users\sushm\AppData\Local\Programs\Python\Python311\python.exe" app.py
