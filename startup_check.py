"""
Startup Guide - AI Legal Auditor
Getting started with the AI Legal Auditor
"""

import os
import sys
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✅ Python {sys.version.split()[0]} OK")
    return True

def check_api_key():
    """Check if OpenAI API key is set"""
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ OPENAI_API_KEY not set in .env")
        print("   → Create .env file with: OPENAI_API_KEY=sk-...")
        return False
    
    key = os.getenv('OPENAI_API_KEY')
    if key.startswith('sk-') and len(key) > 10:
        print("✅ OpenAI API Key configured")
        return True
    else:
        print("❌ Invalid OpenAI API Key format")
        return False

def check_directories():
    """Check and create required directories"""
    dirs = ['uploads', 'outputs', 'datasets', 'frontend']
    
    for dir_name in dirs:
        if os.path.exists(dir_name):
            print(f"✅ {dir_name}/ exists")
        else:
            os.makedirs(dir_name, exist_ok=True)
            print(f"✅ Created {dir_name}/")
    
    return True

def check_dependencies():
    """Check if required Python packages are installed"""
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'openai': 'OpenAI',
        'fitz': 'PyMuPDF',
        'PyPDF2': 'PyPDF2',
        'reportlab': 'ReportLab',
        'dotenv': 'python-dotenv'
    }
    
    all_ok = True
    for import_name, package_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name} - Run: pip install {package_name.lower()}")
            all_ok = False
    
    return all_ok

def main():
    """Run startup checks"""
    print("=" * 60)
    print("🚀 AI LEGAL AUDITOR - STARTUP CHECK")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Directories", check_directories),
        ("Dependencies", check_dependencies),
        ("OpenAI API Key", check_api_key),
    ]
    
    results = []
    for check_name, check_func in checks:
        print(f"\n📋 Checking {check_name}...")
        result = check_func()
        results.append((check_name, result))
    
    print("\n" + "=" * 60)
    print("📊 STARTUP CHECK SUMMARY")
    print("=" * 60)
    
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:10} - {check_name}")
    
    all_pass = all(result for _, result in results)
    
    if all_pass:
        print("\n✅ All checks passed! Ready to start.")
        print("\nTo start the server:")
        print("  cd backend")
        print("  python app.py")
        print("\nThen open frontend/index.html in your browser")
    else:
        print("\n❌ Some checks failed. Please fix the above issues.")
        print("\nFor help:")
        print("  1. Check README.md for detailed setup instructions")
        print("  2. Verify .env file exists with OPENAI_API_KEY")
        print("  3. Run: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
