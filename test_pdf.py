from pdf_reader import extract_text


pdf_path = "uploads/RBIGuidelines.pdf"

text = extract_text(pdf_path)

print(text)


