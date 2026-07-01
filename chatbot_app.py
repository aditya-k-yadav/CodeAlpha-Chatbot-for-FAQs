"""
CodeAlpha Internship - Task 2: Chatbot for FAQs
Author: [Your Name]
Description: An NLP-powered FAQ chatbot using TF-IDF cosine similarity.
             Features a dark-themed Tkinter chat UI.
"""

import tkinter as tk
from tkinter import scrolledtext
import threading
import time
import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from faqs import FAQS

# ── Download required NLTK data ────────────────────────────────────────────────
for pkg in ["stopwords", "wordnet", "omw-1.4"]:
    nltk.download(pkg, quiet=True)


# ── NLP Engine ─────────────────────────────────────────────────────────────────
class FAQEngine:
    """Preprocesses FAQ questions and matches user queries via TF-IDF cosine similarity."""

    THRESHOLD = 0.20  # minimum similarity score to return an answer

    def __init__(self, faqs: list[dict]):
        self.faqs = faqs
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

        # Build TF-IDF matrix from FAQ questions
        self.questions = [faq["question"] for faq in faqs]
        self.clean_questions = [self._preprocess(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.clean_questions)

    def _preprocess(self, text: str) -> str:
        """Lowercase → remove punctuation → tokenize → remove stopwords → lemmatize."""
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        tokens = text.split()
        tokens = [self.lemmatizer.lemmatize(t) for t in tokens if t not in self.stop_words]
        return " ".join(tokens)

    def get_answer(self, user_query: str) -> tuple[str, float]:
        """Return (answer, confidence_score) for the best-matching FAQ."""
        clean_query = self._preprocess(user_query)
        query_vec = self.vectorizer.transform([clean_query])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        best_idx = int(np.argmax(scores))
        best_score = float(scores[best_idx])

        if best_score < self.THRESHOLD:
            return (
                "I'm sorry, I don't have an answer for that. "
                "Try rephrasing your question, or ask about Python, AI, Data Science, or CodeAlpha internship.",
                best_score,
            )
        return self.faqs[best_idx]["answer"], best_score


# ── GUI Chat Application ────────────────────────────────────────────────────────
class ChatbotApp(tk.Tk):
    # Colour palette (Catppuccin Mocha)
    BG        = "#1e1e2e"
    SURFACE   = "#313244"
    BOT_BG    = "#45475a"
    USER_BG   = "#cba6f7"
    USER_FG   = "#1e1e2e"
    BOT_FG    = "#cdd6f4"
    ACCENT    = "#89b4fa"
    SUBTLE    = "#6c7086"
    TEXT      = "#cdd6f4"

    def __init__(self):
        super().__init__()
        self.title("🤖 FAQ Chatbot — CodeAlpha")
        self.geometry("700x600")
        self.resizable(True, True)
        self.configure(bg=self.BG)

        self.engine = FAQEngine(FAQS)
        self._build_ui()
        self._post_bot_message(
            "👋 Hi! I'm your AI FAQ assistant.\n"
            "Ask me anything about Python, Machine Learning, Data Science, or the CodeAlpha internship!"
        )

    # ── UI Construction ────────────────────────────────────────────────────────
    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg="#181825", pady=10)
        header.pack(fill="x")
        tk.Label(
            header, text="🤖  CodeAlpha FAQ Chatbot",
            font=("Segoe UI", 16, "bold"), fg="#cba6f7", bg="#181825"
        ).pack()
        tk.Label(
            header, text="Ask questions about Python, AI, Data Science & more",
            font=("Segoe UI", 9), fg=self.SUBTLE, bg="#181825"
        ).pack()

        # Chat display (canvas + scrollbar for bubble layout)
        chat_frame = tk.Frame(self, bg=self.BG)
        chat_frame.pack(fill="both", expand=True, padx=0, pady=0)

        self.chat_canvas = tk.Canvas(chat_frame, bg=self.BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(chat_frame, command=self.chat_canvas.yview, bg=self.BG)
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.chat_canvas.pack(side="left", fill="both", expand=True)

        self.bubble_frame = tk.Frame(self.chat_canvas, bg=self.BG)
        self.canvas_window = self.chat_canvas.create_window(
            (0, 0), window=self.bubble_frame, anchor="nw"
        )

        self.bubble_frame.bind("<Configure>", self._on_frame_configure)
        self.chat_canvas.bind("<Configure>", self._on_canvas_configure)
        self.chat_canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Input area
        input_frame = tk.Frame(self, bg="#181825", pady=10)
        input_frame.pack(fill="x", side="bottom")

        self.entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg=self.SURFACE, fg=self.TEXT,
            insertbackground=self.ACCENT,
            relief="flat", bd=0,
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(16, 8), ipady=10)
        self.entry.bind("<Return>", lambda e: self._on_send())

        send_btn = tk.Button(
            input_frame, text="Send ➤",
            font=("Segoe UI", 11, "bold"),
            bg="#cba6f7", fg="#1e1e2e",
            relief="flat", cursor="hand2",
            padx=16, pady=8, command=self._on_send,
        )
        send_btn.pack(side="right", padx=(0, 16))

    # ── Bubble helpers ─────────────────────────────────────────────────────────
    def _post_user_message(self, text: str):
        row = tk.Frame(self.bubble_frame, bg=self.BG)
        row.pack(fill="x", padx=12, pady=4, anchor="e")

        bubble = tk.Label(
            row, text=text, font=("Segoe UI", 11),
            bg=self.USER_BG, fg=self.USER_FG,
            wraplength=430, justify="left",
            padx=12, pady=8,
        )
        bubble.pack(side="right")
        self._scroll_bottom()

    def _post_bot_message(self, text: str, score: float = None):
        row = tk.Frame(self.bubble_frame, bg=self.BG)
        row.pack(fill="x", padx=12, pady=4, anchor="w")

        icon = tk.Label(row, text="🤖", bg=self.BG, font=("Segoe UI", 14))
        icon.pack(side="left", anchor="n", padx=(0, 6))

        inner = tk.Frame(row, bg=self.BG)
        inner.pack(side="left", fill="x")

        bubble = tk.Label(
            inner, text=text, font=("Segoe UI", 11),
            bg=self.BOT_BG, fg=self.BOT_FG,
            wraplength=480, justify="left",
            padx=12, pady=8,
        )
        bubble.pack(anchor="w")

        if score is not None:
            conf_text = f"Confidence: {score:.0%}"
            conf_color = "#a6e3a1" if score > 0.5 else "#f9e2af" if score > 0.2 else "#f38ba8"
            tk.Label(
                inner, text=conf_text, font=("Segoe UI", 8),
                bg=self.BG, fg=conf_color
            ).pack(anchor="w", padx=4)

        self._scroll_bottom()

    def _post_typing_indicator(self):
        """Show a temporary 'typing…' bubble that is removed when done."""
        frame = tk.Frame(self.bubble_frame, bg=self.BG)
        frame.pack(fill="x", padx=12, pady=4, anchor="w")
        lbl = tk.Label(
            frame, text="🤖  Thinking…", font=("Segoe UI", 10, "italic"),
            bg=self.BOT_BG, fg=self.SUBTLE, padx=12, pady=6,
        )
        lbl.pack(anchor="w")
        self._scroll_bottom()
        return frame

    # ── Event handlers ─────────────────────────────────────────────────────────
    def _on_send(self):
        query = self.entry.get().strip()
        if not query:
            return
        self.entry.delete(0, "end")
        self._post_user_message(query)

        typing_frame = self._post_typing_indicator()

        def worker():
            time.sleep(0.6)  # small delay for realism
            answer, score = self.engine.get_answer(query)
            self.after(0, lambda: self._deliver_answer(typing_frame, answer, score))

        threading.Thread(target=worker, daemon=True).start()

    def _deliver_answer(self, typing_frame: tk.Frame, answer: str, score: float):
        typing_frame.destroy()
        self._post_bot_message(answer, score)

    # ── Canvas resize helpers ──────────────────────────────────────────────────
    def _on_frame_configure(self, event):
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.chat_canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.chat_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _scroll_bottom(self):
        self.update_idletasks()
        self.chat_canvas.yview_moveto(1.0)


# ── Entry Point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = ChatbotApp()
    app.mainloop()
