from flask import Flask, render_template, request, jsonify
import re
from collections import Counter

app = Flask(__name__)


def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text.strip())


def summarize(text):
    sentences = split_sentences(text)
    sentences = [s for s in sentences if s.strip()]

    if len(sentences) <= 3:
        return text

    return " ".join(sentences[:3])


def explain(text):
    return (
        "Simple Explanation:\n\n"
        + text
        + "\n\nRead the material carefully and identify "
        "the main ideas and important terms."
    )


def practice_questions(text):
    sentences = split_sentences(text)
    questions = []

    for sentence in sentences:
        sentence = sentence.strip()

        if len(sentence.split()) > 5:
            questions.append(
                "Q: Explain the following idea:\n" + sentence
            )

        if len(questions) == 5:
            break

    if not questions:
        return "Please enter more study material to generate questions."

    return "\n\n".join(questions)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json()

    material = data.get("material", "").strip()
    task = data.get("task", "")

    if not material:
        return jsonify({"result": "Please enter study material."})

    if task == "explain":
        result = explain(material)

    elif task == "summary":
        result = summarize(material)

    elif task == "quiz":
        result = practice_questions(material)

    else:
        result = "Please select a valid option."

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)