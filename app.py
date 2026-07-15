from google import genai
from google.genai.errors import ClientError, ServerError
from config import GEMINI_API_KEY
from memory import load_memory, save_memory, clear_memory
from search import google_search
from router import detect_query_type

client = genai.Client(api_key=GEMINI_API_KEY)


def is_realtime_query(query):
    keywords = [
        "today",
        "latest",
        "current",
        "weather",
        "price",
        "bitcoin",
        "stock",
        "news",
        "live",
        "score",
        "match",
        "ipl",
        "gold",
        "silver",
        "temperature"
    ]

    query = query.lower()

    return any(word in query for word in keywords)


print("\nGemini Chatbot\n")
print("Type 'exit' to quit.")
print("Type 'clear' to clear history.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "/clear":
        clear_memory()
        print("\nConversation cleared.\n")
        continue

    if user_input.lower() == "exit":
        break

    history = load_memory()

    prompt = ""

    for chat in history:
        prompt += f"User: {chat['user']}\n"
        prompt += f"Assistant: {chat['bot']}\n"

    prompt += f"User: {user_input}\n"

    # ---------- Real Time Search ----------

    query_type = detect_query_type(user_input)

    if query_type == "REALTIME":
        print("\nSearching Google...\n")

        search_result = google_search(user_input)

        prompt += f"""

    Latest Google Search Result:

    {search_result}

    Use ONLY this information while answering.

    """
    # ---------- Gemini ----------

    try:

        response = client.models.generate_content(
            model="gemini-flash-lite-latest",
            contents=prompt
        )

        bot_reply = response.text

        print("\nGemini:", bot_reply)

        save_memory(user_input, bot_reply)

    except ServerError:
        print("\nGemini server is busy. Please try again later.")

    except ClientError as e:
        print("\nAPI Error:", e)

    except Exception as e:
        print("\nUnexpected Error:", e)