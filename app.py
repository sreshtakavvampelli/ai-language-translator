from flask import Flask, request, jsonify, render_template
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load FAQ
with open("faq.json") as f:
    data = json.load(f)

questions = [item["question"] for item in data]
answers = [item["answer"] for item in data]

vectorizer = TfidfVectorizer(lowercase=True)
X = vectorizer.fit_transform(questions)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    if not user_input.strip():
        return jsonify({"response": "Please enter a question."})

    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)

    score = similarity.max()
    index = similarity.argmax()

    if score < 0.3:
        return jsonify({"response": "Sorry, I don't know the answer to that."})

    return jsonify({"response": answers[index]})

if __name__ == "__main__":
    app.run(debug=True)