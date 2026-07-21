from pdf_reader import extract_text
from llm import generate_response

pdf_path = "uploads/RBIGuidelines.pdf"

document = extract_text(pdf_path)

while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = generate_response(document, question)

    print("\nAnswer:\n")
    print(answer)