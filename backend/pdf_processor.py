"""
PDF Processing Module
Handles text extraction from PDFs
"""

import PyPDF2
import fitz  # PyMuPDF
import os
from typing import Tuple, List


class PDFProcessor:
    def __init__(self):
        self.text = ""
        self.pages = []
    
    def extract_text_from_pdf(self, pdf_path: str) -> Tuple[str, List[dict]]:
        """
        Extract text from PDF using PyMuPDF for better accuracy
        Returns tuple of (full_text, pages_with_text)
        """
        try:
            doc = fitz.open(pdf_path)
            full_text = ""
            pages_data = []
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text()
                full_text += text + "\n"
                pages_data.append({
                    'page_num': page_num + 1,
                    'text': text,
                    'rects': []  # Will be populated with text locations
                })
            
            doc.close()
            self.text = full_text
            self.pages = pages_data
            return full_text, pages_data
        
        except Exception as e:
            print(f"Error extracting PDF: {str(e)}")
            raise
    
    def get_text_locations(self, pdf_path: str, search_text: str) -> List[dict]:
        """
        Get locations of specific text in PDF for highlighting
        Returns list of rectangles with page number and coordinates
        """
        locations = []
        try:
            doc = fitz.open(pdf_path)
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                rects = page.search_for(search_text)
                
                for rect in rects:
                    locations.append({
                        'page': page_num,
                        'rect': [rect.x0, rect.y0, rect.x1, rect.y1]
                    })
            
            doc.close()
            return locations
        
        except Exception as e:
            print(f"Error finding text locations: {str(e)}")
            return []
    
    def get_text(self) -> str:
        """Return extracted text"""
        return self.text
    
    def get_pages(self) -> List[dict]:
        """Return pages data"""
        return self.pages
