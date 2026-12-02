# Hybrid AI FAQ Chatbot

## Live Demo

🚀 [Click Here to Use AI FAQ Chatbot](https://hybrid-ai-faq-chatbot.onrender.com)

Hosted on Render using free cloud hosting.

---

A modern, intelligent FAQ chatbot built using Python,
Flask, Natural Language Processing and Google Gemini AI.

## Project Overview

The Hybrid AI FAQ Chatbot provides automated responses
to frequently asked questions using TF-IDF and cosine
similarity. When no suitable FAQ answer is available,
the chatbot uses Gemini AI to generate a response.

## Features

- Intelligent FAQ matching
- Natural Language Processing
- TF-IDF vectorization
- Cosine similarity matching
- Google Gemini AI integration
- Alternative question recognition
- Responsive dark-themed interface
- Suggested questions
- Animated typing indicator
- Clear chat functionality
- Automatic scrolling
- Secure API credential configuration
- API error handling

## Technologies Used

- Python
- Flask
- Scikit-learn
- HTML5
- CSS3
- JavaScript
- JSON
- Google Gemini API
- Python-dotenv
- Git and GitHub

## How It Works

1. The user enters a question.
2. The chatbot preprocesses the input.
3. The NLP engine searches the FAQ dataset.
4. A suitable FAQ answer is returned if available.
5. Otherwise, Gemini AI generates a response.
6. The answer is displayed in the chat interface.

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a .env file using .env.example as a reference.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never share your actual API key.

## Run the Application

```bash
python app.py
```

Open the following URL in your browser:

http://127.0.0.1:5000/

## Project Structure

```text
Hybrid-AI-FAQ-Chatbot/
├── static/
│   ├── style.css
│   └── script.js
├── templates/
│   └── index.html
├── app.py
├── chatbot.py
├── gemini_ai.py
├── test_gemini.py
├── faqs.json
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Limitations

- Gemini AI requires an internet connection.
- Free-tier API usage limits apply.
- AI-generated answers may contain inaccuracies.
- Conversation history is not permanently stored.

## Future Enhancements

- Voice input and output
- Multilingual interface
- Database integration
- Persistent conversation history
- FAQ administration dashboard

## Author

**Lingam Abhishek**

B.Tech Computer Science and Engineering

## Acknowledgements

Google Gemini AI, Flask and Scikit-learn.