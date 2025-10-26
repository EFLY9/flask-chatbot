# Import libraries
from flask import Flask, render_template, request, redirect
import openai
import os
import time

# ========== 1. BASIC SETUP ==========

# Set your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")


# Define bot personality
BOT_NAME = "BOT"
ROLE = "personal assistant"

SYSTEM_PROMPT = f"""
You are {BOT_NAME}, a friendly and professional {ROLE}.
You know information about the website owner (their name, work, background, etc.).
Answer clearly, conversationally, and only using that known information.
If you’re unsure, say politely that you don’t know yet.
Never mention being an AI.
"""

# Create Flask app
app = Flask(__name__)

# Conversation memory
messages = [{"role": "system", "content": SYSTEM_PROMPT}]


# ========== 2. CORE CHAT FUNCTION ==========

def chat_completion(user_input):
    """Send the conversation to OpenAI and get the assistant reply."""
    messages.append({"role": "user", "content": user_input})

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",       # modern, fast, and conversational
        messages=messages,
        temperature=0.7,
        max_tokens=800
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply


# ========== 3. FLASK ROUTES ==========

@app.route("/")
def index():
    """Main web page."""
    return render_template("index.html")


@app.route("/get")
def get_bot_response():
    """Called by AJAX when the user sends a message."""
    userText = request.args.get('msg')
    return str(chat_completion(userText))


@app.route("/refresh")
def refresh():
    """Clear chat memory and refresh conversation."""
    global messages
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    return redirect("/")


# ========== 4. RUN SERVER ==========
if __name__ == "__main__":
    app.run(debug=True)
