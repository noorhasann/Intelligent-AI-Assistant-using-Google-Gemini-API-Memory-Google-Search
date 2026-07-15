from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def detect_query_type(query):

    prompt = f"""
You are a classifier.

Your job is to classify the user's question.

Reply ONLY with one word.

NORMAL
or
REALTIME

Use REALTIME if the question needs current or latest information.

Examples:

What is Python? -> NORMAL

Explain Machine Learning -> NORMAL

Current Bitcoin Price -> REALTIME

Weather in Mumbai -> REALTIME

Today's IPL Score -> REALTIME

User Question:

{query}
"""

    response = client.models.generate_content(
        model="gemini-flash-lite-latest",
        contents=prompt
    )

    return response.text.strip().upper()