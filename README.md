# Intelligent AI Assistant with Persistent Memory & Real-Time Web Search

An AI assistant built using Google Gemini API, featuring persistent conversation memory, intelligent query routing, and real-time web search integration.

## Features

- Google Gemini API Integration
- Conversation Memory
- Real-Time Google Search
- Weather Information
- Bitcoin Price
- Latest News
- Error Handling
- Clear Conversation Command

## Technologies Used

- Python
- Google Gemini API
- Serper API
- JSON
- dotenv

## Project Structure

```
gemini-chatbot/
│
├── app.py
├── memory.py
├── search.py
├── config.py
├── conversation.json
├── requirements.txt
├── README.md
```

## Conversation Memory

The chatbot stores conversation history in `conversation.json`.

To clear the history, either:
- Use the `/clear` command, or
- Replace the contents of `conversation.json` with:
json[]


## Installation

```bash
git clone <repository-url>

cd gemini-chatbot

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
SERPER_API_KEY=YOUR_API_KEY
```

## Run

```bash
python app.py
```

## Sample Commands

```
What is Python?

Weather in Mumbai today

Current Bitcoin Price

/clear
```

## Future Improvements

- GUI
- Voice Assistant
- Database Memory
- User Authentication

## Author

Noor Hasan
