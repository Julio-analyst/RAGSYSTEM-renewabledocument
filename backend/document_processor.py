import logging
from typing import List, Tuple
from PyPDF2 import PdfReader
import docx

logger = logging.getLogger(__name__)

class DocumentProcessor:
    """Process various document formats"""
    
    CHUNK_SIZE = 500  # Characters per chunk
    CHUNK_OVERLAP = 100  # Overlap between chunks
    
    @staticmethod
    def process_pdf(file_path: str) -> Tuple[str, List[str]]:
        """Extract text from PDF and chunk it"""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += f"\n[Halaman {page_num + 1}]\n" + page.extract_text()
            
            chunks = DocumentProcessor._chunk_text(text)
            return text, chunks
        except Exception as e:
            logger.error(f"Error processing PDF: {str(e)}")
            return "", []
    
    @staticmethod
    def process_docx(file_path: str) -> Tuple[str, List[str]]:
        """Extract text from DOCX and chunk it"""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            chunks = DocumentProcessor._chunk_text(text)
            return text, chunks
        except Exception as e:
            logger.error(f"Error processing DOCX: {str(e)}")
            return "", []
    
    @staticmethod
    def process_txt(file_path: str) -> Tuple[str, List[str]]:
        """Extract text from TXT and chunk it"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
            chunks = DocumentProcessor._chunk_text(text)
            return text, chunks
        except Exception as e:
            logger.error(f"Error processing TXT: {str(e)}")
            return "", []
    
    @staticmethod
    def _chunk_text(text: str) -> List[str]:
        """Split text into chunks with overlap"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + DocumentProcessor.CHUNK_SIZE
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - DocumentProcessor.CHUNK_OVERLAP
        
        return chunks
    
    @staticmethod
    def detect_format(filename: str) -> str:
        """Detect document format from filename"""
        extension = filename.lower().split('.')[-1]
        if extension == 'pdf':
            return 'pdf'
        elif extension in ['docx', 'doc']:
            return 'docx'
        elif extension in ['txt', 'text']:
            return 'txt'
        else:
            return 'unknown'
    
    @staticmethod
    def process_document(file_path: str, filename: str) -> Tuple[str, List[str], str]:
        """Process document based on format"""
        doc_format = DocumentProcessor.detect_format(filename)
        
        if doc_format == 'pdf':
            text, chunks = DocumentProcessor.process_pdf(file_path)
        elif doc_format == 'docx':
            text, chunks = DocumentProcessor.process_docx(file_path)
        elif doc_format == 'txt':
            text, chunks = DocumentProcessor.process_txt(file_path)
        else:
            logger.error(f"Unsupported format: {doc_format}")
            return "", [], "unknown"
        
        return text, chunks, doc_format
