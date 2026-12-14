from flask import Flask, render_template, request, jsonify
import re
from collections import Counter

app = Flask(__name__)


def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text.strip())


def summarize(text):
    sentences = split_sentences(text)

    if len(sentences) <= 3:
        return text

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    word_freq = Counter(words)

    scores = {}

    for sentence in sentences:
        sentence_words = re.findall(
            r'\b[a-zA-Z]+\b', sentence.lower()
        )
        scores[sentence] = sum(
            word_freq[word] for word in sentence_words
        )

    important = sorted(
        sentences,
        key=lambda sentence: scores[sentence],
        reverse=True
    )

    selected = important[:3]

    return " ".join(
        sentence for sentence in sentences
        if sentence in selected
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    text = data.get("text", "").strip()
    task = data.get("task", "summary")

    if not text:
        return jsonify({"error": "Please enter study material."}), 400

    if task == "summary":
        result = summarize(text)

    elif task == "explain":
        result = (
            "Simple Explanation:\n\n" + text +
            "\n\nThis is the main concept explained "
            "in simple terms. Read it carefully and "
            "identify the important points."
        )

    elif task == "questions":
        sentences = split_sentences(text)

        result = "\n".join(
            f"{i+1}. Explain: {sentence}"
            for i, sentence in enumerate(sentences[:5])
        )

    else:
        result = summarize(text)

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)