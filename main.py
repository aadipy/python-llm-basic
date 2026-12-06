import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().with_name(".env"))

api_key = os.getenv('OPENAI_API_KEY')
model = os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')

if not api_key:
    raise RuntimeError('OPENAI_API_KEY is missing. Set it in the project .env file or your environment.')

client = OpenAI(api_key=api_key)

def ask_ai(conservation_history, SYSTEM_INSTRUCTION):
    response = client.responses.create(
        model = model,
        instructions = SYSTEM_INSTRUCTION,
        input = conservation_history
    )

    return response.output_text

def main():

    conservation_history = []
    SYSTEM_INSTRUCTION = """
        You are a senior software engineering assistant.

        Rules:
        1. Explain concepts clearly.
        2. Provide practical examples.
        3. Prefer Python examples when appropriate.
        4. Use simple technical language.
        """
    print("AI based application to test basic LLMs")
    print("Write exit to exit")


    while True:
        question = input('Please enter your input').strip()

        if question.lower() == 'exit':
            print('Goodbye')
            break

        if not question:
            print("Please enter the question")   
            continue

        try:
            conservation_history.append({
                "role": "user",
                "content": question
            })
            answer = ask_ai(conservation_history, SYSTEM_INSTRUCTION)
            conservation_history.append({
                "role": "assistant",
                "content": answer
            })

            print(f'\n AI answer : {answer}')

        except Exception as e:
            print(f"API error : {e}")


if __name__ == "__main__":
    main()