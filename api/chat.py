from flask import Flask, request, jsonify
import os
from groq import Groq

app = Flask(__name__)

@app.route("/api/chat", methods=["POST", "OPTIONS"])
def chat():
    # CORS headers
    if request.method == "OPTIONS":
        res = jsonify({})
        res.headers["Access-Control-Allow-Origin"]  = "*"
        res.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        res.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return res, 200

    try:
        data     = request.get_json()
        messages = data.get("messages", [])
        model    = data.get("model", "llama-3.3-70b-versatile")

        client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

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
        res   = jsonify({"reply": reply})
        res.headers["Access-Control-Allow-Origin"] = "*"
        return res

    except Exception as e:
        res = jsonify({"error": str(e)})
        res.headers["Access-Control-Allow-Origin"] = "*"
        return res, 500

# Vercel needs this
handler = app
