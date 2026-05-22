import ipywidgets as widgets
from IPython.display import display, clear_output
from textblob import TextBlob
from openai import OpenAI
import datetime
import json
import os  # Added to handle environment variables

# =========================================================
# OPENAI API CONFIGURATION
# =========================================================
# This version pulls the key from your environment variables.
# On your machine, run: export OPENAI_API_KEY='your-key-here'
# Or set it in your system environment variables.
# =========================================================

client = OpenAI() # It will automatically look for 'OPENAI_API_KEY' in os.environ

# =========================================================
# SYMBOLIC DREAM DATABASE
# =========================================================

dream_database = {
    "water": "Abundance, emotional clarity, or a flow of new energy.",
    "fire": "Transformation, passion, but also a warning of hidden anger or burnout.",
    "rain": "A sign of emotional release, healing, or washing away the old.",
    "storm": "Inner conflict or a big change coming your way in life.",
    "mountain": "Great challenges ahead, but also a sign of personal growth and strength.",
    "forest": "The subconscious mind; feeling lost or exploring hidden parts of yourself.",
    "snake": "A hidden fear, someone untrustworthy, or a symbol of healing/rebirth.",
    "lion": "Personal power, courage, and leadership.",
    "spider": "Feeling trapped in a situation or a sign of creative energy.",
    "cat": "Independence, mystery, or trusting your intuition.",
    "dog": "Loyalty, friendship, and responsibility.",
    "bird": "Freedom, goals, or spiritual growth.",
    "flying": "Freedom, ambition, or rising above problems.",
    "falling": "Fear, insecurity, or loss of control.",
    "money": "Self-worth, opportunities, or financial thinking.",
    "teeth": "Anxiety, confidence issues, or communication fear.",
    "house": "Represents your personality and inner self.",
    "chase": "Avoiding a problem in real life.",
    "exam": "Stress, pressure, or fear of judgment.",
    "death": "Transformation and new beginnings.",
    "clock": "Time pressure or urgency in life."
}

# =========================================================
# DREAM HISTORY
# =========================================================
history = []

# =========================================================
# LOGIC FUNCTIONS
# =========================================================

def analyze_sentiment(dream_text):
    blob = TextBlob(dream_text)
    polarity = blob.sentiment.polarity
    if polarity > 0: return "Positive 😊"
    elif polarity < 0: return "Negative 😟"
    else: return "Neutral 😐"

def detect_symbols(dream_text):
    return [symbol for symbol in dream_database if symbol.lower() in dream_text.lower()]

def generate_llm_interpretation(dream_text, symbols, sentiment):
    symbol_meanings = "\n".join([f"{s}: {dream_database[s]}" for s in symbols])

    prompt = f"""
    You are an expert dream interpreter and psychologist.
    Analyze the following dream deeply.
    
    Dream: {dream_text}
    Detected Symbols: {symbol_meanings}
    Sentiment: {sentiment}

    Instructions:
    1. Explain emotional, psychological, and symbolic meanings.
    2. Connect to real-life scenarios and give motivational advice.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini", # Standardized model name
        messages=[
            {"role": "system", "content": "You are an intelligent AI dream interpreter."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=500
    )
    return response.choices[0].message.content

def save_history(dream_text, interpretation):
    history.append({
        "time": str(datetime.datetime.now()),
        "dream": dream_text,
        "interpretation": interpretation
    })

def export_history():
    with open("dream_history.json", "w") as file:
        json.dump(history, file, indent=4)

# =========================================================
# GUI COMPONENTS
# =========================================================

title = widgets.HTML(value="<h1 style='color:purple'>🌙 AI Dream Interpreter</h1>")
dream_input = widgets.Textarea(placeholder='Describe your dream here...', layout=widgets.Layout(width='95%', height='150px'))
interpret_button = widgets.Button(description='Interpret Dream', button_style='success', icon='magic')
export_button = widgets.Button(description='Export History', button_style='info', icon='download')
output = widgets.Output()

def on_interpret_clicked(b):
    with output:
        clear_output()
        text = dream_input.value.strip()
        if not text:
            print("❌ Please describe your dream first.")
            return

        print("🔍 Analyzing Dream...")
        sentiment = analyze_sentiment(text)
        symbols = detect_symbols(text)
        
        try:
            interp = generate_llm_interpretation(text, symbols, sentiment)
            print(f"📊 Sentiment: {sentiment}")
            if symbols: print(f"📌 Symbols: {', '.join(symbols).upper()}")
            print("-" * 30)
            print(interp)
            save_history(text, interp)
        except Exception as e:
            print(f"❌ Error: {e}\nEnsure your OPENAI_API_KEY environment variable is set.")

def on_export_clicked(b):
    export_history()
    with output: print("✅ History saved to dream_history.json")

interpret_button.on_click(on_interpret_clicked)
export_button.on_click(on_export_clicked)

# DISPLAY
display(widgets.VBox([title, dream_input, widgets.HBox([interpret_button, export_button]), output]))