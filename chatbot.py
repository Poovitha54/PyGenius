# =============================================================================
# PyGenius Chatbot Engine
# TF-IDF + Cosine Similarity + Keyword Boost + Exact-Title Shortcut
# =============================================================================

import re
import sqlite3
import os
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from knowledge_base import PYTHON_KNOWLEDGE_BASE

# ---------------------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------------------
DB_PATH = os.path.join(os.path.dirname(__file__), "database", "chat_history.db")


def init_db():
    """Create tables if they do not exist."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id  TEXT    NOT NULL,
            role        TEXT    NOT NULL,
            message     TEXT    NOT NULL,
            timestamp   TEXT    NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stats (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            total_questions INTEGER DEFAULT 0
        )
    """)
    cur.execute("INSERT OR IGNORE INTO stats (id, total_questions) VALUES (1, 0)")
    conn.commit()
    conn.close()


def save_message(session_id: str, role: str, message: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO chat_history (session_id, role, message, timestamp) VALUES (?, ?, ?, ?)",
        (session_id, role, message, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    if role == "user":
        cur.execute("UPDATE stats SET total_questions = total_questions + 1 WHERE id = 1")
    conn.commit()
    conn.close()


def get_history(session_id: str = None, limit: int = 50) -> list:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    if session_id:
        cur.execute(
            "SELECT role, message, timestamp FROM chat_history "
            "WHERE session_id=? ORDER BY id DESC LIMIT ?",
            (session_id, limit)
        )
    else:
        cur.execute(
            "SELECT role, message, timestamp FROM chat_history ORDER BY id DESC LIMIT ?",
            (limit,)
        )
    rows = cur.fetchall()
    conn.close()
    return [{"role": r[0], "message": r[1], "timestamp": r[2]} for r in reversed(rows)]


def clear_history(session_id: str = None):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    if session_id:
        cur.execute("DELETE FROM chat_history WHERE session_id=?", (session_id,))
    else:
        cur.execute("DELETE FROM chat_history")
    conn.commit()
    conn.close()


def get_total_questions() -> int:
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT total_questions FROM stats WHERE id=1")
        row = cur.fetchone()
        conn.close()
        return row[0] if row else 0
    except Exception:
        return 0


# ---------------------------------------------------------------------------
# TF-IDF Chatbot Engine
# ---------------------------------------------------------------------------

# Explicit aliases so natural phrasings map unambiguously to the right topic.
# These are checked BEFORE the vector model — highest priority.
TOPIC_ALIASES = {
    # Lists
    "lists":                "lists",
    "what is a list":       "lists",
    "what are lists":       "lists",
    "python list":          "lists",
    "list in python":       "lists",
    "list methods":         "lists",
    # For loop
    "for loop":             "for loop",
    "for loop example":     "for loop",
    "how does for loop work": "for loop",
    "explain for loop":     "for loop",
    # While loop
    "while loop":           "while loop",
    "explain while loop":   "while loop",
    # Tuples
    "tuples":               "tuples",
    "what is a tuple":      "tuples",
    # Sets
    "sets":                 "sets",
    "what is a set":        "sets",
    # Strings
    "strings":              "strings",
    "what is a string":     "strings",
    # Dictionaries
    "dictionaries":         "dictionaries",
    "what is a dictionary": "dictionaries",
    "dict in python":       "dictionaries",
    # Functions
    "what is a function":   "functions",
    "how to define a function": "functions",
    # Lambda
    "lambda":               "lambda functions",
    "lambda function":      "lambda functions",
    "what is lambda":       "lambda functions",
    # List comprehension
    "list comprehension":   "list comprehension",
    "what is list comprehension": "list comprehension",
    # OOP
    "oop":                  "oop concepts",
    "oops":                 "oop concepts",
    "object oriented":      "oop concepts",
    "oop concepts":         "oop concepts",
    # Classes
    "class":                "classes and objects",
    "classes":              "classes and objects",
    "what is a class":      "classes and objects",
    # Inheritance
    "inheritance":          "inheritance",
    "what is inheritance":  "inheritance",
    # Polymorphism
    "polymorphism":         "polymorphism",
    # Encapsulation
    "encapsulation":        "encapsulation",
    # Abstraction
    "abstraction":          "abstraction",
    # Exception handling
    "exception handling":   "exception handling",
    "try except":           "exception handling",
    "error handling":       "exception handling",
    # File handling
    "file handling":        "file handling",
    "file operations":      "file handling",
    # Recursion
    "recursion":            "recursion",
    "recursive":            "recursion",
    # Python introduction
    "what is python":       "python introduction",
    "python introduction":  "python introduction",
    # Variables
    "variables":            "variables",
    "what is a variable":   "variables",
    # Data types
    "data types":           "data types",
    "data type":            "data types",
    # Operators
    "operators":            "operators",
    # Conditionals
    "if else":              "if else",
    "if-else":              "if else",
    "elif":                 "if else",
    "if elif else":         "if else",
    "if statement":         "conditional statements",
    "conditional":          "conditional statements",
    # Loops (generic)
    "loops":                "loops",
    # Arrays
    "arrays":               "arrays",
    "numpy array":          "arrays",
    # Modules
    "modules":              "modules",
    "what is a module":     "modules",
    # Packages
    "packages":             "packages",
    "pip":                  "packages",
    # Libraries
    "python libraries":     "python libraries",
    "libraries":            "python libraries",
    "numpy":                "python libraries",
    "pandas":               "python libraries",
}

# Confidence threshold — scores below this return a fallback
SIMILARITY_THRESHOLD = 0.12

# How much keyword/alias boost contributes vs TF-IDF cosine score
BOOST_WEIGHT = 0.40


class PyGeniusChatbot:
    """
    Matches natural language Python questions to knowledge base entries via:
      1. Exact alias table lookup (instant, highest priority)
      2. TF-IDF cosine similarity + keyword overlap boost
    """

    def __init__(self):
        self._topics  = list(PYTHON_KNOWLEDGE_BASE.keys())
        self._corpus  = self._build_corpus()
        self._vectorizer = TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 3),
            stop_words="english",
            sublinear_tf=True,
            min_df=1,
        )
        self._tfidf_matrix = self._vectorizer.fit_transform(self._corpus)

    # ------------------------------------------------------------------
    # Corpus builder
    # ------------------------------------------------------------------

    def _build_corpus(self) -> list:
        """
        One document per topic. Title + key + keywords are repeated 3× to
        give them extra weight vs the body text.
        """
        corpus = []
        for key, info in PYTHON_KNOWLEDGE_BASE.items():
            title_rep = f"{info['title']} " * 3
            key_rep   = f"{key} " * 3
            kw_text   = " ".join(info.get("keywords", [])) + " "
            kw_rep    = kw_text * 2            # repeat keywords for weight
            body      = self._strip_html(info["answer"])
            doc = (title_rep + key_rep + kw_rep + body).lower()
            corpus.append(doc)
        return corpus

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    @staticmethod
    def _strip_html(html: str) -> str:
        text = re.sub(r"<[^>]+>", " ", html)
        text = re.sub(r"&[a-zA-Z]+;", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    @staticmethod
    def _normalise(text: str) -> str:
        text = text.lower().strip()
        # Remove trailing "?" and common filler
        text = re.sub(r"\?+$", "", text).strip()
        text = re.sub(r"\b(please|tell me|can you|could you|explain|describe|"
                      r"give me|show me|what is|what are|how does|how do|"
                      r"i want to know about|i want to learn)\b", " ", text)
        text = re.sub(r"[^\w\s]", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    def _alias_lookup(self, raw_query: str) -> str | None:
        """
        Check the alias table with both the raw query and a cleaned version.
        Returns a topic key or None.
        """
        checks = [
            raw_query.lower().strip().rstrip("?"),
            self._normalise(raw_query),
        ]
        for q in checks:
            if q in TOPIC_ALIASES:
                return TOPIC_ALIASES[q]
            # Partial match — if query contains an alias phrase
            for alias, key in TOPIC_ALIASES.items():
                if alias in q:
                    return key
        return None

    def _keyword_boost(self, query: str, topic_key: str) -> float:
        """
        Score 0-1: fraction of topic keywords that appear in the query.
        Exact multi-word keyword matches score higher than single-word hits.
        """
        kws = PYTHON_KNOWLEDGE_BASE[topic_key].get("keywords", [])
        if not kws:
            return 0.0

        total_weight = 0.0
        matched_weight = 0.0

        for kw in kws:
            kw_lower = kw.lower()
            words = kw_lower.split()
            weight = len(words)          # multi-word kw worth more
            total_weight += weight
            if kw_lower in query:
                matched_weight += weight
            elif all(w in query for w in words):
                matched_weight += weight * 0.7

        if total_weight == 0:
            return 0.0
        return min(matched_weight / total_weight, 1.0)

    # ------------------------------------------------------------------
    # Main entry point
    # ------------------------------------------------------------------

    def get_answer(self, user_question: str) -> dict:
        if not user_question or not user_question.strip():
            return self._fallback("Please enter a question.")

        # --- 1. Alias shortcut (fastest + most accurate) ---
        alias_key = self._alias_lookup(user_question)
        if alias_key and alias_key in PYTHON_KNOWLEDGE_BASE:
            info = PYTHON_KNOWLEDGE_BASE[alias_key]
            return {
                "answer":     info["answer"],
                "topic":      info["title"],
                "category":   info.get("category", "General"),
                "confidence": 1.0,
                "found":      True,
            }

        query = self._normalise(user_question)

        # --- 2. TF-IDF cosine similarity ---
        try:
            q_vec  = self._vectorizer.transform([query])
            scores = cosine_similarity(q_vec, self._tfidf_matrix).flatten()
        except Exception as exc:
            return self._fallback(f"Processing error: {exc}")

        # --- 3. Combine with keyword boost ---
        boosted = []
        for idx, tfidf_score in enumerate(scores):
            boost    = self._keyword_boost(query, self._topics[idx])
            combined = (1 - BOOST_WEIGHT) * float(tfidf_score) + BOOST_WEIGHT * boost
            boosted.append((idx, combined))

        boosted.sort(key=lambda x: x[1], reverse=True)
        best_idx, best_score = boosted[0]

        # --- 4. Confidence gate ---
        if best_score < SIMILARITY_THRESHOLD:
            return self._fallback(
                f"I couldn't find a confident match for "
                f"<em>\"{user_question}\"</em>.<br>"
                "Try rephrasing, or pick a topic from the sidebar."
            )

        topic_key  = self._topics[best_idx]
        topic_info = PYTHON_KNOWLEDGE_BASE[topic_key]

        return {
            "answer":     topic_info["answer"],
            "topic":      topic_info["title"],
            "category":   topic_info.get("category", "General"),
            "confidence": round(best_score, 4),
            "found":      True,
        }

    # ------------------------------------------------------------------
    # Fallback
    # ------------------------------------------------------------------

    @staticmethod
    def _fallback(hint: str = "") -> dict:
        body = f"""
<h3>🤔 I'm not sure about that.</h3>
<p>{hint}</p>
<p>Here are topics I know well — try asking about one of these:</p>
<ul>
  <li><strong>Basics:</strong> Python Introduction, Variables, Data Types, Operators</li>
  <li><strong>Control Flow:</strong> If-Else, For Loop, While Loop, Loops</li>
  <li><strong>Functions:</strong> Functions, Lambda, Recursion, List Comprehension</li>
  <li><strong>Data Structures:</strong> Lists, Tuples, Sets, Dictionaries, Strings, Arrays</li>
  <li><strong>OOP:</strong> Classes, Inheritance, Polymorphism, Encapsulation, Abstraction</li>
  <li><strong>Advanced:</strong> Exception Handling, File Handling, Modules, Packages, Libraries</li>
</ul>
<p>💡 <em>Example: "Explain inheritance" or "What is list comprehension?"</em></p>
"""
        return {
            "answer":     body,
            "topic":      "Not Found",
            "category":   "",
            "confidence": 0.0,
            "found":      False,
        }


# ---------------------------------------------------------------------------
# Module-level singleton — reused across all requests
# ---------------------------------------------------------------------------
_chatbot_instance: PyGeniusChatbot | None = None


def get_chatbot() -> PyGeniusChatbot:
    global _chatbot_instance
    if _chatbot_instance is None:
        _chatbot_instance = PyGeniusChatbot()
    return _chatbot_instance
