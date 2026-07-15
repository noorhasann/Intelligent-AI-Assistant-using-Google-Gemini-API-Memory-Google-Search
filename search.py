import requests
from config import SERPER_API_KEY


def google_search(query):
    url = "https://google.serper.dev/search"

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "q": query
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code != 200:
        return None

    data = response.json()

    # Answer Box (Best Result)
    if "answerBox" in data:
        answer = data["answerBox"]

        if "answer" in answer:
            return answer["answer"]

        if "snippet" in answer:
            return answer["snippet"]

    # Organic Results
    if "organic" in data:
        organic = data["organic"]

        if len(organic) > 0:
            first = organic[0]

            title = first.get("title", "")
            snippet = first.get("snippet", "")

            return f"{title}\n\n{snippet}"

    return "No search results found."