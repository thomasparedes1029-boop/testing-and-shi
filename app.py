from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Use HuggingFace zero-shot classifier (can detect topics like "terrorism", "violence", "surveillance")
classifier = pipeline("zero-shot-classification")

# Define categories to detect
labels = ["terrorism", "violence", "hate speech", "surveillance", "leak", "government threat", "neutral", "positive"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    text = data.get("message")
    result = classifier(text, labels)
    top_label = result["labels"][0]
    top_score = result["scores"][0]

    response = {
        "label": top_label,
        "score": round(top_score * 100, 2),
        "input": text
    }
    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)
