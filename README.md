# Ramayana Chatbot

A lightweight, character-based Ramayana storytelling website. Visitors can choose a character and explore predefined questions and answers from that character’s perspective.

## Features

- Browse 32 Ramayana characters.
- Each character has a dedicated page with its own predefined Q&A content.
- Answers are available in English, Hindi, Gujarati, and Sanskrit.
- Changing the language selector immediately updates the currently displayed answer without selecting the question again.
- Questions are presented in a changing selection on character pages.
- No login or registration is required.

## How it works

This project does not use AI or generate answers dynamically. The questions and answers are written directly into each character’s HTML page. Selecting a question displays its saved answer in the chosen language. Changing the language selector while an answer is open immediately switches that same answer to the selected language; no translation service or internet connection is needed.

There is no database, Firebase service, or external answer API. Flask is used only to serve the home page and character pages.

## Technology

- Python
- Flask
- HTML5
- CSS3
- JavaScript

## Run locally

1. Install Python 3.10 or later.
2. Open a terminal in the project folder.
3. (Optional but recommended) Create and activate a virtual environment.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the website:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

## Project structure

```text
ramayana_chatbot/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   ├── style.css
│   └── wood_image.jpg
└── templates/
    ├── index.html
    └── [character].html
```

## Note

The project is an educational storytelling interface, not an AI chatbot. Its content is predefined in the character pages.
