import json

from google import genai

import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY =os.getenv("GEMINI_API_KEY")

Client = genai.Client(api_key=GEMINI_API_KEY)


def scan_image(image):

    image_bytes= image.read()


    prompt = """
    Analyze this food or meal image.
    Extract the following information:
    1. Food name (concise, max 100 characters, include estimated portion size).
    2. Meal category.
    3. Estimated calories (in kcal).
    4. Estimated protein (in grams).
    5. Estimated sugar (in grams).
    6. Estimated carbohydrates (in grams).
    7. Estimated fat (in grams).
    Available meal categories:
    breakfast, lunch, dinner, snacks.
    If the meal category cannot be identified,
    return dinner.
    All numeric values must be non-negative numbers (default to 0 if unknown).
    Return only valid JSON with these fields:
    name, meal, calories, protein, sugar, carbohydrates, fat.
    """

    response = Client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            prompt,
            {
                "inline_data": {
                    "mime_type": image.content_type,
                    "data": image_bytes
                }
            }
        ],
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)

