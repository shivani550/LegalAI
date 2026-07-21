# prompt.py


def build_prompt(document, question):

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the information present in the document.

If the answer is not found in the document,
reply:

"I could not find that information in the document."

Document:

{document}

Question:

{question}

Answer:
"""

    return prompt.strip()