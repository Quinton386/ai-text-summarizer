from flask import Flask, render_template, request
from groq import Groq
import os

app = Flask(__name__)

client = Groq(
    api_key="YOUR_API_KEY_HERE"
)

def summarize_text(text):
    response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "Summarize text clearly."},
            {"role": "user", "content": text}
        ],
        model="llama3-8b-8192"
    )
    return response.choices[0].message.content

@app.route("/", methods=["GET", "POST"])
def index():
    original_text = ""
    summary = ""

    if request.method == "POST":
        file = request.files["file"]

        if file and file.filename.endswith(".txt"):
            original_text = file.read().decode("utf-8")
            summary = summarize_text(original_text)
        else:
            summary = "Upload a valid .txt file"

    return render_template("index.html", original_text=original_text, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
