
# Gemini AI Chatbot

## Project Overview
Gemini AI Chatbot is a basic AI-powered chatbot developed using Python and Google's Gemini API. It allows users to ask questions and receive AI-generated responses in real time through an interactive web interface built using Streamlit.

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- Streamlit
- Python-dotenv

## Features
- Interactive chatbot interface.
- Real-time AI-generated responses.
- Supports multiple questions in a conversation.
- Maintains conversation context using chat sessions.
- Secure API key management using environment variables.

## Project Structure

Gemini_AI_Chatbot/
- app.py
- chatbot.py
- .env
- .gitignore
- requirements.txt
- README.md

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Gemini_AI_Chatbot
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio:
https://aistudio.google.com/

### 5. Run the Application

```bash
streamlit run app.py
```

The chatbot will open in your web browser.

## How It Works

1. The user enters a question in the Streamlit interface.
2. Python receives the user's input.
3. The Gemini API processes the question.
4. Google's Gemini model generates an AI response.
5. The chatbot displays the response to the user.

## Learning Outcomes

- Understanding API integration using Python.
- Learning how to use Google's Gen AI SDK.
- Understanding LLM-based chatbot development.
- Working with environment variables for API security.
- Building interactive applications using Streamlit.

## Future Improvements

- Add conversation history management.
- Add PDF-based question answering using RAG.
- Add file upload functionality.
- Improve chatbot interface and user experience.

## Author

Sakshi Bagul
