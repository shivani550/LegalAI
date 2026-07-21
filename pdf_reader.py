from pypdf import PdfReader


def extract_text(pdf_path):

    reader = PdfReader(pdf_path)

    print(f"Number of pages: {len(reader.pages)}")

    full_text = ""

    for page_number, page in enumerate(reader.pages, start=1):

        print(f"Reading page {page_number}")

        text = page.extract_text()

        if text:
            full_text += text + "\n"

    return full_text