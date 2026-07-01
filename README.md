# 🤖 FAQ Chatbot 

An NLP-powered FAQ chatbot with a dark-themed chat UI. Uses **TF-IDF + Cosine Similarity** to match user questions to the closest FAQ answer — no API, no internet needed.

---

## Features
- NLP pipeline: tokenization, stopword removal, lemmatization (NLTK)
- TF-IDF vectorization + cosine similarity matching (scikit-learn)
- 20+ FAQs covering Python, ML/AI, Data Science, and CodeAlpha internship
- Confidence score shown per answer (color-coded)
- Typing indicator for a natural chat feel
- Fully offline — no API key required

---

## Setup & Run

### 1. Create Conda Environment
```bash
conda create -n chatbot_env python=3.10 -y
conda activate chatbot_env
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Chatbot
```bash
python chatbot_app.py
```

---

## How It Works

```
User types question
       ↓
  Preprocessing
  (lowercase → remove punctuation → stopwords → lemmatize)
       ↓
  TF-IDF Vectorization
       ↓
  Cosine Similarity vs all FAQs
       ↓
  Best match returned (if score ≥ 0.20)
       ↓
  Display answer + confidence score
```

---

## Adding Custom FAQs
Edit `faqs.py` and add entries to the `FAQS` list:
```python
{
    "question": "Your question here?",
    "answer": "Your answer here.",
},
```
No other changes needed — the engine auto-indexes all questions.

---

## Libraries Used
| Library | Purpose |
|---|---|
| `nltk` | Tokenization, stopwords, lemmatization |
| `scikit-learn` | TF-IDF vectorizer, cosine similarity |
| `numpy` | Array operations |
| `tkinter` | GUI (built into Python) |

---

## Project Structure
```
CodeAlpha_FAQChatbot/
├── chatbot_app.py   # Main GUI application
├── faqs.py          # FAQ dataset (edit to customize)
├── requirements.txt # Dependencies
└── README.md        # This file
```

---
## 📜 License

This project is open source and free to use for learning purposes.


## ⭐ If you like this project

Give it a star ⭐ and improve it further!