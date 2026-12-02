import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

try:
    client = genai.Client(api_key=api_key)

    print("Testing Gemini API...")
    print("Model:", model)

    response = client.models.generate_content(
        model=model,
        contents="Explain artificial intelligence in two sentences."
    )

    print("\nGemini API connected successfully!")
    print("\nAI Response:")
    print(response.text)

except Exception as e:
    print("Gemini API Error:", type(e).__name__)
    print("Status:", getattr(e, "code", "Unknown"))
