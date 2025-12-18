from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
print("MAIN_API_KEY:", API_KEY[:10] + "...")

client = OpenAI(api_key=API_KEY)


def chat_with_ai(user_message: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Tum ek helpful assistant ho jo simple Hindi + thoda English mein answer deta hai."
            },
            {"role": "user", "content": user_message},
        ]
    )
    return response.choices[0].message.content.strip()


def main():
    print("Simple AI Prototype Chatbot (type 'exit' to quit)")
    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Bye! 👋")
            break

        try:
            reply = chat_with_ai(user_input)
            print("Bot:", reply)
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
