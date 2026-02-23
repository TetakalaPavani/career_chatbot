from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=API_KEY)

def get_gemini_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",   # ✅ Use this
        contents=prompt
    )
    return response.text