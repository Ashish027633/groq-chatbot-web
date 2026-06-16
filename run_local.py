# ============================================================
#  Local Test Server — Groq Chatbot Web Version
#  Sirf run karo: python run_local.py
# ============================================================

import subprocess, sys

# Auto-install
print("📦 Libraries install ho rahi hain...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "flask", "groq", "python-dotenv", "-q"])
print("✅ Ready!\n")

import os, json
from flask import Flask, request, jsonify, send_from_directory
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder=".")

# ── Serve index.html ──────────────────────────────────────
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# ── Chat API ──────────────────────────────────────────────
@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data     = request.get_json()
        messages = data.get("messages", [])
        model    = data.get("model", "llama-3.3-70b-versatile")

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            return jsonify({"error": "GROQ_API_KEY nahi mili! .env file check karo."}), 400

        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=model,
            messages=[{
                "role": "system",
                "content": "You are a friendly helpful AI assistant with memory. Keep replies concise."
            }] + messages,
            max_tokens=1024,
            temperature=0.7,
        )
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── Start Server ──────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 45)
    print("  🚀 Local Server Chal Raha Hai!")
    print("=" * 45)
    print("  👉 Browser mein yeh kholo:")
    print("     http://localhost:5000")
    print()
    print("  Band karne ke liye: Ctrl + C")
    print("=" * 45 + "\n")
    app.run(debug=False, port=5000)
