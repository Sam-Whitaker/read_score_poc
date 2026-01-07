import textstat
from pypdf import PdfReader
from docx import Document
import io

def extract_text_from_pdf(file_stream):
    """Extracts text from a PDF file stream."""
    try:
        reader = PdfReader(file_stream)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF: {e}"

def extract_text_from_docx(file_stream):
    """Extracts text from a DOCX file stream."""
    try:
        doc = Document(file_stream)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        return f"Error reading DOCX: {e}"

def extract_text(uploaded_file):
    """Determines file type and extracts text accordingly."""
    if uploaded_file is None:
        return None
    
    file_type = uploaded_file.name.split('.')[-1].lower()
    
    try:
        if file_type == 'pdf':
            return extract_text_from_pdf(uploaded_file)
        elif file_type in ['docx', 'doc']:
            return extract_text_from_docx(uploaded_file)
        elif file_type == 'txt':
            return uploaded_file.read().decode("utf-8")
        else:
            return "Unsupported file type."
    except Exception as e:
        return f"Error processing file: {e}"

def analyze_readability(text):
    """Calculates Flesch-Kincaid scores."""
    if not text or len(text.strip()) == 0:
        return None
        
    return {
        "Flesch-Kincaid Grade": textstat.flesch_kincaid_grade(text),
        "Flesch Reading Ease": textstat.flesch_reading_ease(text),
        "Word Count": textstat.lexicon_count(text, removepunct=True),
        "Sentence Count": textstat.sentence_count(text)
    }
