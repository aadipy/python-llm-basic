import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from models import InterviewResponse

load_dotenv(Path(__file__).resolve().with_name(".env"))

api_key = os.getenv('OPENAI_API_KEY')
model = os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')

if not api_key:
    raise RuntimeError('OPENAI_API_KEY is missing. Set it in the project .env file or your environment.')

client = OpenAI(api_key=api_key)

def ask_ai(conservation_history, SYSTEM_INSTRUCTION):
    response = client.responses.parse(
        model = model,
        instructions = SYSTEM_INSTRUCTION,
        input = conservation_history,
        text_format = InterviewResponse
    )

    return response.output_parsed

def main():

    conversation_history = []
    SYSTEM_INSTRUCTION = """
        You are a senior software engineering assistant and you need to answer the questions in a simple and easy to understand way. 
        the response should be in structured format with the following sections:
        question: <the question asked by the user>
        answer: <the answer to the question>
        difficulty: <the difficulty level of the question, easy, medium, hard>
        example: <provide a practical example to illustrate the answer>
        key_points: <list the key points of the answer in bullet points>
        follow_up_questions: <provide 2-3 follow up questions that the user can ask to learn more about the topic>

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
            conversation_history.append({
                "role": "user",
                "content": question
            })
            answer = ask_ai(conversation_history, SYSTEM_INSTRUCTION)


            if answer is None:
                print("No answer received from the AI.")
                continue
            conversation_history.append({
                "role": "assistant",
                "content": answer.model_dump_json()
            })

            print(f"Question: {answer.question} \n")
            print(f"Answer: {answer.answer} \n")
            print(f"Difficulty: {answer.difficulty} \n")
            print(f"Example: {answer.example} \n")
            print(f"Key Points: {', '.join(answer.key_points)}  \n")
            print(f"Follow-up Questions: {', '.join(answer.follow_up_questions)} \n")

        except Exception as e:
            print(f"API error : {e}")


if __name__ == "__main__":
    main()