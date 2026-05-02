from pypdf import PdfReader
import re

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


def clean_text(text):
    # remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # remove unwanted characters
    text = re.sub(r'[^\w\s.,!?-]', '', text)

    return text.strip()
