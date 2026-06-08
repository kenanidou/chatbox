from flask import Flask, request, jsonify, render_template, session
import google.generativeai as genai
import uuid

app = Flask(__name__)
app.secret_key = b'chatbox-secret-key-2024'

# Αποθήκευση ιστορικού ανά session (in-memory)
conversations = {}

@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    api_key = data.get("api_key", "").strip()
    user_message = data.get("message", "").strip()
    session_id = session.get("session_id", "default")

    if not api_key:
        return jsonify({"error": "Δεν δόθηκε API key."}), 400
    if not user_message:
        return jsonify({"error": "Το μήνυμα είναι κενό."}), 400

    # Ρύθμιση Gemini
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.0-flash",
            system_instruction="Είσαι ένας χρήσιμος βοηθός. Απαντάς στα ελληνικά εκτός αν ο χρήστης γράψει σε άλλη γλώσσα."
        )
    except Exception as e:
        return jsonify({"error": f"Σφάλμα αρχικοποίησης: {str(e)}"}), 401

    # Ανάκτηση ή δημιουργία ιστορικού
    if session_id not in conversations:
        conversations[session_id] = []

    history = conversations[session_id]

    try:
        # Μετατροπή ιστορικού σε Gemini format
        gemini_history = []
        for msg in history:
            role = "user" if msg["role"] == "user" else "model"
            gemini_history.append({"role": role, "parts": [msg["content"]]})

        chat_session = model.start_chat(history=gemini_history)
        response = chat_session.send_message(user_message)
        assistant_reply = response.text

        # Αποθήκευση στο ιστορικό
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": assistant_reply})

        return jsonify({
            "reply": assistant_reply,
            "message_count": len(history) // 2
        })

    except Exception as e:
        error_msg = str(e)
        if "api_key" in error_msg.lower() or "invalid" in error_msg.lower() or "403" in error_msg:
            return jsonify({"error": "Μη έγκυρο API key. Ελέγξτε το key σας."}), 401
        return jsonify({"error": f"Σφάλμα API: {error_msg}"}), 500

@app.route("/api/clear", methods=["POST"])
def clear():
    session_id = session.get("session_id", "default")
    if session_id in conversations:
        conversations[session_id] = []
    return jsonify({"ok": True})

if __name__ == "__main__":
    print("🚀 Chatbox server running at http://localhost:5000")
    app.run(debug=True, port=5000)
