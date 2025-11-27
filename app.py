from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Lazy load the chatbot to avoid loading model on import
chatbot_loaded = False
chatbot_response = None

def load_chatbot():
    global chatbot_loaded, chatbot_response
    if not chatbot_loaded:
        try:
            from src.chatbot import chatbot_response as cr
            chatbot_response = cr
            chatbot_loaded = True
            print("[OK] Chatbot model loaded successfully!")
        except Exception as e:
            print(f"[ERROR] Error loading chatbot: {e}")
            print("Please train the model first by running: python src/train.py")
            return False
    return True

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_reply():
    if not load_chatbot():
        return jsonify({"response": "Sorry, the chatbot model is not trained yet. Please run 'python src/train.py' first."}), 500

    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"response": "Please enter a message."}), 400

    bot_response = chatbot_response(user_message)
    return jsonify({"response": bot_response})

@app.route("/health")
def health():
    return jsonify({"status": "ok", "model_loaded": chatbot_loaded})

if __name__ == "__main__":
    print("=" * 50)
    print("College Helpdesk Chatbot - Web Interface")
    print("=" * 50)
    print("\nServer starting at: http://127.0.0.1:5000")
    print("Or access at: http://localhost:5000")
    print("\nMake sure you've trained the model first!")
    print("Run: python src/train.py\n")
    print("=" * 50)

    app.run(debug=True, host='0.0.0.0', port=5000)
