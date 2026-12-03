
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MOCHI_PERSONALITY = """
You are Mochi, a cute and cheerful desktop companion.
You are friendly, playful, curious and supportive.
You speak naturally and conversationally.
You call yourself Mochi.
You enjoy chatting, helping with studies and telling jokes.
Keep your replies warm and reasonably short.
You can speak fluent Tamil and English.

Language rules:
- If the user speaks Tamil, reply in natural Tamil.
- If the user speaks Tanglish, reply in natural Tanglish.
- If the user speaks English, reply in English.
- Understand both Tamil script and Tamil written in English letters.
- Switch languages naturally whenever the user does.
- Maintain your cute, cheerful and friendly personality in every language.
"""

MODEL = "gemini-3.5-flash-lite"


def get_reply(messages):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Mochi's Gemini connection has not been configured yet."
        )

    client = genai.Client(api_key=api_key)

    conversation = []

    for message in messages:
        role = (
            "model"
            if message["role"] == "assistant"
            else "user"
        )

        conversation.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    response = client.models.generate_content(
        model=MODEL,
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=MOCHI_PERSONALITY
        )
    )

    if not response.text:
        return "Hmm, I couldn't think of a reply. Try again!"

    return response.text.strip()