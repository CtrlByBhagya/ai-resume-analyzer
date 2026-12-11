import io
from werkzeug.datastructures import FileStorage
from reportlab.pdfgen import canvas
from docx import Document

from analyzer.extract import extract_text

def create_pdf():
    pdf_buffer = io.BytesIO()
    pdf = canvas.Canvas(pdf_buffer)

    pdf.drawString(100, 750, "Name: Rahul Sharma")
    pdf.drawString(100, 720, "Skills: Python, SQL, Flask")

    pdf.save()
    pdf_buffer.seek(0)

    return FileStorage(
        stream=pdf_buffer,
        filename="resume.pdf",
        content_type="application/pdf"
    )
def create_docx():
    doc = Document()

    doc.add_paragraph("Name: Rahul Sharma")
    doc.add_paragraph("Skills: Python, SQL, Flask")

    doc_buffer = io.BytesIO()
    doc.save(doc_buffer)
    doc_buffer.seek(0)

    return FileStorage(
        stream=doc_buffer,
        filename="resume.docx",
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )

def test_pdf_extraction():
    file = create_pdf()

    text = extract_text(file)

    assert "Rahul Sharma" in text
    assert "Python, SQL, Flask" in text

def test_docx_extraction():
    file = create_docx()

    text = extract_text(file)

    assert "Rahul Sharma" in text
    assert "Python, SQL, Flask" in text
def test_empty_pdf():
    pdf_buffer = io.BytesIO()
    pdf = canvas.Canvas(pdf_buffer)
    pdf.save()
    pdf_buffer.seek(0)

    file = FileStorage(
        stream=pdf_buffer,
        filename="empty.pdf",
        content_type="application/pdf"
    )

    assert extract_text(file) == ""
def test_corrupt_pdf():
    file = FileStorage(
        stream=io.BytesIO(b"This is not a valid PDF"),
        filename="corrupt.pdf",
        content_type="application/pdf"
    )

    assert extract_text(file) == ""
def test_unsupported_file_type():
    file = FileStorage(
        stream=io.BytesIO(b"Some text"),
        filename="resume.txt",
        content_type="text/plain"
    )

    assert extract_text(file) == ""
def test_missing_file():
    assert extract_text(None) == ""