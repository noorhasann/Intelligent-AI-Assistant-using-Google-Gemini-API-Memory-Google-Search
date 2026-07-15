from google import genai
from google.genai.errors import ClientError, ServerError
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def detect_query_type(query):

    prompt = f"""
You are a routing classifier.

Reply ONLY with:

NORMAL

or

REALTIME

Rules:

Return NORMAL for:
- General knowledge
- Programming
- Mathematics
- Personal memory questions
- Questions that can be answered from previous conversation

Examples:

What is Python? -> NORMAL

Who are you? -> NORMAL

My name is Noor. -> NORMAL

What is my name? -> NORMAL

What did I ask earlier? -> NORMAL

Explain Machine Learning -> NORMAL

Return REALTIME only if the answer depends on information from the internet right now.

Examples:

Today's weather in Mumbai -> REALTIME

Current Bitcoin price -> REALTIME

Latest IPL score -> REALTIME

Breaking news -> REALTIME

Question:

{query}
"""
    try:
        response = client.models.generate_content(
            model="gemini-flash-lite-latest",
            contents=prompt
        )

        result = response.text.upper()

        if "REALTIME" in result:
            return "REALTIME"

        return "NORMAL"

    except (ServerError, ClientError):
        return "NORMAL"

    except Exception:
        return "NORMAL"