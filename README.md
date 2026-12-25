# 🐍 PyGenius — Personal Python AI Chatbot

> A beautiful, modern, full-stack Python Question-Answering chatbot built with Flask, TF-IDF matching, and a premium dark UI.

---

## 📸 Features

| Feature | Details |
|---|---|
| 🤖 Smart AI Matching | TF-IDF + cosine similarity with keyword boosting |
| 📚 30 Python Topics | From basics to advanced — all with code examples |
| 💻 Syntax Highlighting | Code blocks highlighted with Highlight.js |
| 📋 Copy Code | One-click copy on every code block |
| 💾 Chat History | Persistent SQLite storage per session |
| 🌙 Dark / Light Mode | Preference saved to localStorage |
| 📱 Responsive | Mobile, tablet, and desktop |
| 🔍 Topic Search | Filter topics on the Learn page |
| ⚡ Suggested Questions | Quick-start prompts on the chat page |

---

## 🗂️ Project Structure

```
PyGenius/
│
├── app.py                  # Flask application & API routes
├── chatbot.py              # TF-IDF chatbot engine + SQLite helpers
├── knowledge_base.py       # 30 Python topics knowledge base
├── requirements.txt        # Python dependencies
│
├── database/
│   └── chat_history.db     # Auto-created on first run
│
├── templates/
│   ├── index.html          # Landing / home page
│   ├── chat.html           # Chatbot interface
│   ├── learn.html          # Python learning section
│   └── about.html          # About page
│
├── static/
│   ├── css/
│   │   └── style.css       # Premium dark navy UI styles
│   └── js/
│       └── script.js       # All frontend logic
│
└── README.md
```

---

## ⚙️ Installation & Setup (Windows)

### Prerequisites
- Python 3.9 or higher
- pip (comes with Python)

### Step 1 — Open a terminal in the project folder

```cmd
cd "C:\Users\Raja\OneDrive\Desktop\PyGenius"
```

### Step 2 — Create a virtual environment (recommended)

```cmd
python -m venv venv
venv\Scripts\activate
```

### Step 3 — Install dependencies

```cmd
pip install -r requirements.txt
```

### Step 4 — Run the application

```cmd
python app.py
```

### Step 5 — Open your browser

```
http://127.0.0.1:5000
```

---

## 🌐 Pages

| URL | Description |
|---|---|
| `/` | Home / Landing page with stats and feature highlights |
| `/chat` | The AI chatbot interface |
| `/learn` | Browse all 30 Python topics with cards |
| `/about` | Project info, tech stack, and how it works |

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/chat` | Submit a question, receive an answer |
| `GET` | `/api/topics` | List all topics grouped by category |
| `GET` | `/api/history` | Get session chat history |
| `DELETE` | `/api/history` | Clear chat history |
| `GET` | `/api/stats` | Live stats (questions answered, topic count) |
| `GET` | `/api/suggested` | Suggested starter questions |

### Example — POST /api/chat

**Request:**
```json
{
  "question": "What is a lambda function?"
}
```

**Response:**
```json
{
  "answer": "<h3>⚡ What is a Lambda Function?</h3>...",
  "topic": "Lambda Functions",
  "category": "Intermediate",
  "confidence": 0.812,
  "found": true,
  "session_id": "abc123..."
}
```

---

## 📖 Sample Questions

Try asking any of these in the chatbot:

- `What is Python?`
- `Explain Python variables`
- `Difference between list and tuple`
- `What is a function?`
- `Explain OOP concepts`
- `What is inheritance?`
- `Explain exception handling`
- `What is list comprehension?`
- `Explain recursion with an example`
- `What are Python libraries?`
- `How do lambda functions work?`
- `Explain encapsulation`
- `What is a dictionary in Python?`
- `How does file handling work?`
- `What is the difference between a module and a package?`

---

## 🧠 How the Chatbot Works

1. User types a natural language Python question.
2. JavaScript sends a `POST` to `/api/chat`.
3. Flask validates and passes the question to the chatbot engine.
4. **TF-IDF vectorisation** transforms the query into a numeric vector.
5. **Cosine similarity** is computed against all 30 topic documents.
6. A **keyword boost** (35% weight) improves short-query accuracy.
7. The best-matching topic is returned (or a friendly fallback if confidence is too low).
8. The HTML answer is rendered with **syntax-highlighted code blocks**.
9. The exchange is saved to **SQLite** for chat history.

---

## 🛠️ Technologies

- **Backend:** Python 3, Flask 3
- **NLP Engine:** scikit-learn (TF-IDF + cosine similarity)
- **Database:** SQLite (via Python's built-in `sqlite3`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (ES6+)
- **Code Highlighting:** Highlight.js (GitHub Dark theme)
- **Icons:** Font Awesome 6
- **Fonts:** Google Fonts — Inter, JetBrains Mono

---

## 👨‍💻 Author

Built as a college project demonstrating full-stack web development, NLP-based question answering, and modern UI/UX design.

---

*PyGenius — Learn Python smarter. Ask anything. Get instant answers.*
