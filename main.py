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

def ask_ai(question):
    response = client.responses.create(
        model = model,
        input = question
    )

    return response.output_text

def main():
    print("AI based application to test basic LLMs")
    print("Write exit to exit")

    while True:
        question = input('Please enter your input')

        if question.lower() == 'exit':
            print('Goodbye')
            break

        if not question:
            print("Please enter the question")   
            continue

        try:
            answer = ask_ai(question)
            print(f'\n AI answer : {answer}')
        except Exception as e:
            print(f"API error : {e}")


if __name__ == "__main__":
    main()