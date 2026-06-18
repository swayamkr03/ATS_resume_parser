import pdfplumber
from io import BytesIO
from docx import Document


async def extract_text_from_pdf(file):
    pdf_bytes = await file.read()

    text = ""

    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text.strip()


async def extract_text_from_docx(file):
    docx_bytes = await file.read()

    text = ""

    document = Document(BytesIO(docx_bytes))

    for paragraph in document.paragraphs:
        if paragraph.text:
            text += paragraph.text + "\n"

    return text.strip()

async def extract_text_from_txt(file):
    txt_bytes = await file.read()
    return txt_bytes.decode("utf-8", errors="ignore").strip()

async def extract_text_from_file(file):
    filename = file.filename.lower()

    if filename.endswith(".pdf"):
        return await extract_text_from_pdf(file)

    if filename.endswith(".docx"):
        return await extract_text_from_docx(file)

    if filename.endswith(".txt"):
        return await extract_text_from_txt(file)
    

    return ""
