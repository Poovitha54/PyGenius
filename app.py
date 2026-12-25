# =============================================================================
# PyGenius — Flask Application
# =============================================================================

from flask import (
    Flask, render_template, request,
    jsonify, session as flask_session
)
import uuid
import os
from chatbot import get_chatbot, init_db, save_message, get_history, clear_history, get_total_questions
from knowledge_base import PYTHON_KNOWLEDGE_BASE, TOPIC_CATEGORIES, SUGGESTED_QUESTIONS, get_topics_count

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "pygenius-secret-2024-xK9mP3")

# Initialise database on startup
init_db()

# ---------------------------------------------------------------------------
# Session helpers
# ---------------------------------------------------------------------------

def _get_session_id() -> str:
    """Return (or create) a unique session ID stored in the browser session."""
    if "session_id" not in flask_session:
        flask_session["session_id"] = str(uuid.uuid4())
    return flask_session["session_id"]


# ---------------------------------------------------------------------------
# Page Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    total_q   = get_total_questions()
    topics_n  = get_topics_count()
    return render_template(
        "index.html",
        total_questions=total_q,
        topics_count=topics_n,
        suggested=SUGGESTED_QUESTIONS
    )


@app.route("/chat")
def chat():
    session_id = _get_session_id()
    history    = get_history(session_id, limit=100)
    return render_template(
        "chat.html",
        history=history,
        suggested=SUGGESTED_QUESTIONS,
        topics=list(PYTHON_KNOWLEDGE_BASE.keys()),
        categories=TOPIC_CATEGORIES
    )


@app.route("/learn")
def learn():
    topics_by_category = {}
    for category, keys in TOPIC_CATEGORIES.items():
        topics_by_category[category] = []
        for key in keys:
            info = PYTHON_KNOWLEDGE_BASE.get(key, {})
            topics_by_category[category].append({
                "key"       : key,
                "title"     : info.get("title", key.title()),
                "short_desc": info.get("short_desc", ""),
                "difficulty": info.get("difficulty", category),
                "category"  : category
            })
    return render_template("learn.html", topics_by_category=topics_by_category,
                           topics_total=get_topics_count())


@app.route("/about")
def about():
    return render_template("about.html", topics_count=get_topics_count())


# ---------------------------------------------------------------------------
# API Endpoints
# ---------------------------------------------------------------------------

@app.route("/api/chat", methods=["POST"])
def api_chat():
    """
    POST /api/chat
    Body: { "question": "...", "session_id": "..." (optional) }
    Returns: { "answer": "...", "topic": "...", "confidence": 0.9, "found": true }
    """
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({"error": "No question provided."}), 400
    if len(question) > 500:
        return jsonify({"error": "Question too long (max 500 characters)."}), 400

    # Determine session
    session_id = data.get("session_id") or _get_session_id()

    # Get answer from chatbot
    chatbot = get_chatbot()
    result  = chatbot.get_answer(question)

    # Persist both messages
    save_message(session_id, "user", question)
    save_message(session_id, "bot",  result["topic"])   # save topic title for history

    return jsonify({
        "answer"    : result["answer"],
        "topic"     : result["topic"],
        "category"  : result.get("category", ""),
        "confidence": result["confidence"],
        "found"     : result["found"],
        "session_id": session_id
    })


@app.route("/api/topics", methods=["GET"])
def api_topics():
    """
    GET /api/topics
    Returns all available topics grouped by category.
    """
    topics = []
    for key, info in PYTHON_KNOWLEDGE_BASE.items():
        topics.append({
            "key"       : key,
            "title"     : info["title"],
            "category"  : info.get("category", "General"),
            "difficulty": info.get("difficulty", "Beginner"),
            "short_desc": info.get("short_desc", "")
        })
    return jsonify({
        "topics"    : topics,
        "total"     : len(topics),
        "categories": list(TOPIC_CATEGORIES.keys())
    })


@app.route("/api/history", methods=["GET"])
def api_history():
    """
    GET /api/history?session_id=...&limit=50
    Returns chat history for a session.
    """
    session_id = request.args.get("session_id") or _get_session_id()
    limit      = min(int(request.args.get("limit", 50)), 200)
    history    = get_history(session_id, limit)
    return jsonify({
        "history"   : history,
        "count"     : len(history),
        "session_id": session_id
    })


@app.route("/api/history", methods=["DELETE"])
def api_clear_history():
    """
    DELETE /api/history
    Body: { "session_id": "..." }  — clears that session only.
    Omit body to clear all history.
    """
    data       = request.get_json(silent=True) or {}
    session_id = data.get("session_id")
    clear_history(session_id)
    return jsonify({"success": True, "message": "Chat history cleared."})


@app.route("/api/stats", methods=["GET"])
def api_stats():
    """GET /api/stats — returns live stats for the homepage counter."""
    return jsonify({
        "total_questions": get_total_questions(),
        "topics_count"   : get_topics_count()
    })


@app.route("/api/suggested", methods=["GET"])
def api_suggested():
    """GET /api/suggested — returns the list of suggested questions."""
    return jsonify({"questions": SUGGESTED_QUESTIONS})


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------

@app.errorhandler(404)
def not_found(e):
    return render_template("index.html",
                           total_questions=get_total_questions(),
                           topics_count=get_topics_count(),
                           suggested=SUGGESTED_QUESTIONS), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error. Please try again."}), 500


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("  🐍 PyGenius — Python Q&A Chatbot")
    print("  Running at: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(debug=True, host="127.0.0.1", port=5000)
