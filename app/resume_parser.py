import os
from pypdf import PdfReader

def parse_resume(path):
    ext = os.path.splitext(path)[1].lower()

    # TXT Resume
    if ext == ".txt":
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    # PDF Resume
    elif ext == ".pdf":
        reader = PdfReader(path)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

        return text

    else:
        raise ValueError("Unsupported file format. Only .txt and .pdf allowed")
