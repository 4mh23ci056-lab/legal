#!/usr/bin/env python3
"""
Test PDF Upload Script
Creates a test PDF and uploads it to the Flask server
"""

import requests
import os

# Create a simple test PDF using reportlab
try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    
    # Create test PDF
    test_pdf_path = "test_document.pdf"
    c = canvas.Canvas(test_pdf_path, pagesize=letter)
    c.drawString(100, 750, "TEST LEGAL DOCUMENT")
    c.drawString(100, 700, "This is a test PDF for upload")
    c.drawString(100, 650, "Annual Fee: $99")
    c.drawString(100, 600, "Privacy Policy: Your data will be shared with third parties")
    c.drawString(100, 550, "Cancellation Fee: $200 if cancelled within 6 months")
    c.save()
    
    print(f"✅ Test PDF created: {test_pdf_path}")
    print(f"   File size: {os.path.getsize(test_pdf_path)} bytes")
    
    # Try to upload
    print("\nAttempting to upload to http://localhost:5000/analyze ...")
    
    with open(test_pdf_path, 'rb') as f:
        files = {'file': f}
        try:
            response = requests.post('http://localhost:5000/analyze', files=files, timeout=120)
            print(f"\n✅ Response Status: {response.status_code}")
            print(f"Response Data: {response.json()}")
        except Exception as e:
            print(f"\n❌ Upload Error: {str(e)}")
            
except Exception as e:
    print(f"Error: {str(e)}")
    import traceback
    traceback.print_exc()
