# 🌙 AI Dream Interpreter

An intelligent, GUI-based Python application that utilizes **Natural Language Processing (NLP)** and **Large Language Models (LLM)** to provide deep, psychological insights into your dreams.

## 🚀 Overview
The **AI Dream Interpreter** transforms vague dream recollections into structured psychological insights. By combining a local symbolic database with the reasoning power of OpenAI's `gpt-4o-mini`, it analyzes:
1. **Emotional Polarity:** Is the dream's underlying tone positive, negative, or neutral?
2. **Symbolism:** What do traditional archetypes (snakes, mountains, flying) represent?
3. **Contextual Narrative:** How do these elements combine to relate to your real-life challenges?

---

## ✨ Key Features
* **Secure Integration:** Uses Environment Variables for OpenAI API authentication (no hardcoded keys).
* **Contextual Intelligence:** Uses `gpt-4o-mini` to provide human-like, empathetic explanations.
* **Sentiment Analysis:** Built-in `TextBlob` logic to detect the "vibe" of your subconscious.
* **Interactive Notebook GUI:** Built using `ipywidgets` for a clean, responsive user experience.
* **Exportable Journal:** Save your interpretations to a `dream_history.json` file.

---

## 🛠️ Installation

1.  **Clone or download** this repository.
2.  **Install the required dependencies:**
    ```bash
    pip install openai ipywidgets textblob
    ```

---

## 🔑 API Configuration (Security Best Practice)
This project is designed to be secure. It does **not** store your API key in the code. Instead, it looks for an environment variable named `OPENAI_API_KEY`.

### **How to set your API Key:**

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY='your-actual-key-here'