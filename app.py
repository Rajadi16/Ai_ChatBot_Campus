from flask import Flask, render_template, request, jsonify
from src.chatbot import chatbot_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_reply():
    user_message = request.json.get("message")
    bot_response = chatbot_response(user_message)
    return jsonify({"response": bot_response})

if __name__ == "__main__":
    print("Mi Camp Chatbot Web Interface Starting...")
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True)
