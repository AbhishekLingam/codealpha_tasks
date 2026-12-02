import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv(Path(__file__).parent / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

# Initialize Gemini client
client = None

if API_KEY and MODEL:
    client = genai.Client(api_key=API_KEY)


# Generate AI response
def get_ai_response(user_input):

    if not user_input.strip():
        return "Please enter a valid question."

    if client is None:
        return "AI service is currently unavailable."

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a friendly and professional "
                    "AI FAQ assistant. Provide accurate, "
                    "clear and concise answers. "
                    "If you are unsure, say so. "
                    "Do not invent company-specific information."
                ),
                temperature=0.3,
                max_output_tokens=1024
            )
        )

        if response.text:
            return response.text.strip()

        return "Sorry, I couldn't generate a response."

    except Exception as e:

        error_code = getattr(e, "code", None)

        print("Gemini error:", type(e).__name__, error_code)

        if error_code == 429:
            return "AI usage limit reached. Please try again later."

        if error_code == 503:
            return "AI service is temporarily unavailable."

        return "Sorry, AI is currently unavailable."


# Test Gemini AI independently
if __name__ == "__main__":

    print("Gemini AI Assistant is running!")
    print("Model:", MODEL)
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ")

        if question.lower().strip() == "exit":
            print("AI: Goodbye!")
            break

        print("AI:", get_ai_response(question))
        