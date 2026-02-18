import pdfplumber

def extract_text_from_pdf(file_path):
    try:
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                if page.extract_text():
                    text += page.extract_text()

        if len(text.strip()) < 100:
            return "", "partial", 0.4, "Very little text extracted"

        return text, "success", 0.9, ""

    except Exception as e:
        return "", "failed", 0.0, str(e)
