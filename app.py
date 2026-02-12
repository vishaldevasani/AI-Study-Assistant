from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

app = Flask(__name__)

# Read HuggingFace token
HF_TOKEN = os.getenv("HF_TOKEN")

# HuggingFace Router endpoint
API_URL = "https://router.huggingface.co/v1/chat/completions"

# Required headers
headers = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost:5000",
    "X-Title": "AIStudyAssistant"
}

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# AI Question Endpoint
@app.route("/ask", methods=["POST"])
def ask():
    question = request.json.get("question")

    payload = {
        "model": "meta-llama/Meta-Llama-3-8B-Instruct",
        "messages": [
            {
                "role": "system",
                "content": "You are a beginner-friendly programming tutor. Explain Java concepts in simple English with examples."
            },
            {
                "role": "user",
                "content": question
            }
        ],
        "temperature": 0.7,
        "max_tokens": 400
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)

        print("STATUS:", response.status_code)
        print("RAW:", response.text)

        data = response.json()

        if "choices" in data:
            reply = data["choices"][0]["message"]["content"]
        else:
            reply = "AI is busy. Please try again after 10 seconds."

        return jsonify({"reply": reply})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"reply": "Server error occurred. Please try again."})


if __name__ == "__main__":
    app.run(debug=True)
