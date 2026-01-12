import os
import pdfplumber
import docx
import openpyxl

def read_file(filepath):
    """
    Detects file type and dispatches to appropriate reader.
    Returns extracted text content.
    """
    ext = os.path.splitext(filepath)[1].lower()
    
    try:
        if ext == '.pdf':
            return _read_pdf(filepath)
        elif ext == '.docx':
            return _read_docx(filepath)
        elif ext == '.xlsx':
            return _read_excel(filepath)
        elif ext == '.txt':
            return _read_txt(filepath)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
    except Exception as e:
        raise RuntimeError(f"Error reading file {filepath}: {str(e)}")

def _read_pdf(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            extract = page.extract_text()
            if extract:
                text += extract + "\n"
    return text.strip()

def _read_docx(filepath):
    doc = docx.Document(filepath)
    return "\n".join([para.text for para in doc.paragraphs]).strip()

def _read_excel(filepath):
    wb = openpyxl.load_workbook(filepath, data_only=True)
    text = []
    for sheet in wb.worksheets:
        for row in sheet.iter_rows(values_only=True):
            # Convert cell values to string and join, filtering None
            row_text = " ".join([str(cell) for cell in row if cell is not None])
            if row_text.strip():
                text.append(row_text)
    return "\n".join(text).strip()

def _read_txt(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read().strip()
