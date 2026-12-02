from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({
            "response": "Please enter a question."
        })

    response = get_response(message)

    return jsonify({
        "response": response
    })


@app.route("/test")
def test():
    return "AI FAQ Chatbot Backend is working successfully!"


if __name__ == "__main__":
    app.run(debug=True)