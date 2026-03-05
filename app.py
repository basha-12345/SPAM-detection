"""
Flask Web Application for Email Spam Detection
================================================
A beautiful web interface to demonstrate the spam detection model.

Usage:
    python app.py

Then open http://localhost:5000 in your browser.
"""

import os
import sys
import joblib
from flask import Flask, render_template, request, jsonify

# ─────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "spam_classifier.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "model", "vectorizer.pkl")

app = Flask(__name__)

# ─────────────────────────────────────────────────────
# Load Model
# ─────────────────────────────────────────────────────
model = None
vectorizer = None


def load_model():
    """Load the trained model and vectorizer."""
    global model, vectorizer

    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
        print("❌ Model not found! Please run 'python train_model.py' first.")
        sys.exit(1)

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    print("✅ Model and vectorizer loaded successfully!")


# ─────────────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────────────
@app.route("/")
def index():
    """Render the main page."""
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """Predict whether an email is spam or ham."""
    data = request.get_json()
    email_text = data.get("email", "").strip()

    if not email_text:
        return jsonify({"error": "Please enter an email message."}), 400

    # Transform and predict
    email_vector = vectorizer.transform([email_text])
    prediction = model.predict(email_vector)[0]
    probabilities = model.predict_proba(email_vector)[0]

    result = {
        "prediction": "spam" if prediction == 1 else "ham",
        "label": "Spam Email 🚫" if prediction == 1 else "Normal Email ✅",
        "confidence": round(float(max(probabilities)) * 100, 2),
        "spam_probability": round(float(probabilities[1]) * 100, 2),
        "ham_probability": round(float(probabilities[0]) * 100, 2),
    }

    return jsonify(result)


@app.route("/batch-predict", methods=["POST"])
def batch_predict():
    """Predict multiple emails at once."""
    data = request.get_json()
    emails = data.get("emails", [])

    if not emails:
        return jsonify({"error": "No emails provided."}), 400

    results = []
    for email_text in emails:
        email_text = email_text.strip()
        if not email_text:
            continue

        email_vector = vectorizer.transform([email_text])
        prediction = model.predict(email_vector)[0]
        probabilities = model.predict_proba(email_vector)[0]

        results.append({
            "email": email_text[:100] + ("..." if len(email_text) > 100 else ""),
            "prediction": "spam" if prediction == 1 else "ham",
            "confidence": round(float(max(probabilities)) * 100, 2),
        })

    return jsonify({"results": results})


# ─────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────
if __name__ == "__main__":
    load_model()
    print("\n🌐 Starting web application...")
    print("📍 Open http://localhost:5000 in your browser\n")
    app.run(debug=True, host="0.0.0.0", port=5000)
