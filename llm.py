from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

import torch

from config import *
from prompt import build_prompt

print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

print("Model loaded successfully!\n")




def generate_response(document, question):

    prompt = build_prompt(document, question)

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    input_length = inputs["input_ids"].shape[1]

    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        temperature=TEMPERATURE,
        top_p=TOP_P,
        do_sample=DO_SAMPLE
    )

    generated_tokens = outputs[0][input_length:]

    answer = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    )

    return answer.strip()



if __name__ == "__main__":

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        answer = generate_response(question)

        print("\nAI:\n")

        print(answer)