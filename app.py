from flask import Flask, render_template, request
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = genai.Client(
api_key=os.getenv("GEMINI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    mode = ""
    question = ""

    if request.method == "POST":

        question = request.form.get("question", "")
        subject = request.form.get("subject", "General")
        mode = request.form.get("mode", "explain")

    if mode == "explain":

        prompt = f"""
        You are LearnMate.

        You are a {subject} tutor.

        Explain the following topic to a beginner:

        {question}

        Use this format:

        Simple Explanation

        Real-Life Example

        Key Points
        """

    elif mode == "notes":

        prompt = f"""
        Create concise exam revision notes.

        Topic:
        {question}

        Include:

        Definition

        Important Points

        Formulae (if any)

        Quick Revision Bullets
        """

    elif mode == "quiz":

        prompt = f"""
        Create 5 quiz questions on:

        {question}

        Put all answers at the end under:

        ANSWER KEY
        """

    elif mode == "flashcards":

        prompt = f"""
        Create 5 study flashcards.

        Topic:
        {question}

        Format:

        Flashcard 1

        Question:
        ...

        Answer:
        ...

        Continue until Flashcard 5.
        """

    else:

        prompt = f"""
        Explain:

        {question}
        """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text

    return render_template(
        "index.html",
        answer=answer,
        mode=mode,
    question=question
)


if __name__ == "__main__":
    app.run(debug=True)
