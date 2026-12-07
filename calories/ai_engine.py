
import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY =os.getenv("GEMINI_API_KEY")
# pip install -U google-genai
from google import genai

# Authenticate with capitalized Client
client = genai.Client(api_key=GEMINI_API_KEY)

prompt = "Explain Django in a few words."

# Use the correct model parameter, identifier, and pass contents
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[prompt]
)

print(response.text)