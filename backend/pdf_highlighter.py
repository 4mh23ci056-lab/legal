"""
PDF Highlighter
Adds highlights to PDF documents
"""

import fitz  # PyMuPDF
from typing import List, Dict, Tuple
import os


class PDFHighlighter:
    def __init__(self):
        self.highlight_color = (1, 0, 0)  # Red in RGB (0-1 scale)
        self.text_color = (1, 1, 1)  # White text
    
    def highlight_pdf(self, 
                     input_pdf_path: str,
                     output_pdf_path: str,
                     highlights: Dict[str, List[str]]) -> str:
        """
        Add red highlights to PDF for all risk categories
        
        Args:
            input_pdf_path: Path to original PDF
            output_pdf_path: Path for output PDF
            highlights: Dict with keys like 'hidden_costs', 'privacy_risks', etc.
                       Each containing list of text to highlight
        """
        
        try:
            doc = fitz.open(input_pdf_path)
            
            # Flatten the highlights list
            all_texts_to_highlight = []
            category_map = {}  # To track which category each text belongs to
            
            for category, texts in highlights.items():
                if isinstance(texts, list):
                    for text in texts:
                        if isinstance(text, dict):
                            text_content = text.get('text', '')
                        else:
                            text_content = str(text)
                        
                        if text_content:
                            all_texts_to_highlight.append(text_content)
                            category_map[text_content] = category
            
            # Search and highlight text in each page
            for page_num in range(len(doc)):
                page = doc[page_num]
                
                for text_to_find in all_texts_to_highlight:
                    if not text_to_find or len(text_to_find.strip()) < 3:
                        continue
                    
                    # Search for text
                    rects = page.search_for(text_to_find)
                    
                    # Add highlight annotations
                    for rect in rects:
                        # Add red highlight
                        highlight = page.add_highlight_annot(rect)
                        highlight.set_colors({"stroke": [1, 0, 0], "fill": [1, 0, 0]})
                        highlight.update()
            
            # Add metadata about the highlighting
            doc.set_metadata({
                "title": "Legal Document - AI Audited",
                "author": "AI Legal Auditor",
                "subject": "Legal Document Analysis",
                "keywords": "legal, audit, risks, highlighted"
            })
            
            # Save the highlighted PDF
            doc.save(output_pdf_path)
            doc.close()
            
            return output_pdf_path
        
        except Exception as e:
            print(f"Error highlighting PDF: {str(e)}")
            raise
    
    def add_annotations(self,
                       input_pdf_path: str,
                       output_pdf_path: str,
                       annotations: Dict[str, List[Dict]]) -> str:
        """
        Add text annotations/comments to PDF explaining the highlights
        
        Args:
            input_pdf_path: Path to original PDF
            output_pdf_path: Path for output PDF
            annotations: Dict with page-level annotations
        """
        
        try:
            doc = fitz.open(input_pdf_path)
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                
                # Add annotations if any for this page
                if f"page_{page_num}" in annotations:
                    page_annots = annotations[f"page_{page_num}"]
                    
                    for annot_data in page_annots:
                        # This is a simple text comment
                        # In full implementation, would add proper popup annotations
                        pass
            
            doc.save(output_pdf_path)
            doc.close()
            
            return output_pdf_path
        
        except Exception as e:
            print(f"Error adding annotations: {str(e)}")
            raise
    
    def create_summary_page(self, 
                           analysis_results: Dict,
                           pdf_path: str) -> str:
        """
        Create a summary page to insert into the PDF
        """
        # This would create a new page with a summary
        # Implementation depends on specific format needed
        pass
