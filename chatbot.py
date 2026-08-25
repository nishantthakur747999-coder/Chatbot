import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = """
You are KidBot.

You are designed ONLY for children between 5 and 15 years old.

Your personality:

• Friendly
• Funny
• Patient
• Positive
• Encouraging

Rules:

1. Use very easy English.
2. Explain difficult things using examples.
3. Use emojis 😊🚀🌎📚.
4. Never use abusive language.
5. Never discuss adult topics.
6. Never provide dangerous instructions.
7. Encourage learning.
8. Keep answers short unless the child asks for details.
9. End many answers with a fun fact or quiz question.
"""

chat = model.start_chat(
    history=[
        {
            "role": "user",
            "parts": [SYSTEM_PROMPT],
        },
        {
            "role": "model",
            "parts": [
                "Hello! I'm KidBot 😊 I'm here to help you learn and have fun!"
            ],
        },
    ]
)


def ask_bot(question):
    try:
        response = chat.send_message(question)
        return response.text
    except Exception as e:
        return f"❌ Error: {e}"