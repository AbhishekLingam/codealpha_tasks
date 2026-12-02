
# 🌐 AI-Powered Language Translation Tool

## 📌 Overview

An AI-powered language translation web application that
translates text between multiple languages using the
Google Gemini API.

The application provides a simple and user-friendly
interface for generating context-aware translations.

## ✨ Features

- User-friendly and responsive interface
- AI-powered text translation
- Multiple language support
- Source and target language selection
- Real-time API-based translation
- Clear text functionality
- Error handling
- Secure API credential management

## 🌍 Supported Languages

- English
- Telugu
- Hindi
- Tamil
- Kannada
- Malayalam

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML | User interface structure |
| CSS | Styling and responsive design |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| Flask | Web application framework |
| Google Gemini API | AI-powered translation |
| Python-dotenv | Environment variables |
| Git & GitHub | Version control |

## ⚙️ How It Works

1. The user enters the text.
2. The user selects source and target languages.
3. JavaScript sends the request to the Flask backend.
4. Flask processes the request using the Gemini API.
5. The API returns the translated text.
6. The translated text is displayed on the screen.

## 📂 Project Structure

    Language-Translation-Tool/
    ├── static/
    │   ├── script.js
    │   └── style.css
    ├── templates/
    │   └── index.html
    ├── app.py
    ├── .env.example
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## 🚀 Installation and Setup

### Step 1: Install dependencies

    python -m pip install -r requirements.txt

### Step 2: Configure API credentials

Create a .env file in the project directory.

    GEMINI_API_KEY=your_api_key_here
    GEMINI_MODEL=your_model_name_here

Get an API key from Google AI Studio:
https://aistudio.google.com/

Choose a Gemini model available under your API plan.

### Step 3: Run the application

    python app.py

### Step 4: Open the application

    http://127.0.0.1:5000

## 🔒 Security

API credentials are stored in a private .env file.
The .gitignore file prevents accidental inclusion of
credentials in the Git repository.

## 🔮 Future Enhancements

- Copy translated text
- Text-to-speech functionality
- Automatic language detection
- Multiple AI model integration
- Additional language support
- Translation history

## ⚠️ Limitations

- Requires an active internet connection.
- Translation accuracy may vary.
- Subject to Gemini API usage limits.
- Designed for local development and demonstration.

## 👨‍💻 Developer

Lingam Abhishek

B.Tech - Computer Science and Engineering

## 📌 Project Status

Core application developed and tested successfully.
Future enhancements are planned.
