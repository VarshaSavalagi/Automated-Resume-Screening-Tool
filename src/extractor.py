from PyPDF2 import PdfReader
from docx import Document


def extract_pdf_text(file_path):

    text = ""

    try:
        reader = PdfReader(file_path)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    except Exception as e:
        print(f"PDF Error: {e}")

    return text


def extract_docx_text(file_path):

    text = ""

    try:
        doc = Document(file_path)

        for para in doc.paragraphs:
            text += para.text + " "

    except Exception as e:
        print(f"DOCX Error: {e}")

    return text