from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_resume_text(uploaded_file, filename=None):
    """Extract text from an uploaded PDF or DOCX file-like object."""
    name = (filename or getattr(uploaded_file, "name", "")).lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Please upload a PDF or DOCX resume.")
