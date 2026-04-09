from PyPDF2 import PdfReader

def extract_text_from_pdf(file):
    """Simple wrapper to extract text from a PDF file-like object."""
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
        return text.strip()
    except Exception as e:
        return f"Error: {str(e)}"
