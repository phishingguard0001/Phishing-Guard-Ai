from flask import Flask, request, jsonify
import joblib
import pandas as pd
import re
import os
from feature_extractor import extract_features

app = Flask(__name__)

# Load Models
url_model = joblib.load("url_model.pkl")
email_model = joblib.load("email_model.pkl")
email_vectorizer = joblib.load("email_vectorizer.pkl")


# ---------------- URL Detection ----------------
@app.route("/detect/url", methods=["POST"])
def detect_url():
    data = request.get_json()
    url = data.get("url", "")

    features = extract_features(url)
    input_df = pd.DataFrame([features])

    prediction = url_model.predict(input_df)[0]
    confidence = max(url_model.predict_proba(input_df)[0])

    return jsonify({
        "type": "url",
        "result": int(prediction),
        "message": "Phishing" if prediction == 1 else "Safe",
        "confidence": round(float(confidence), 3)
    })


# ---------------- Email Detection ----------------
@app.route("/detect/email", methods=["POST"])
def detect_email():
    data = request.get_json()
    text = data.get("text", "")

    text = re.sub(r"From:.*", "", text)
    text = re.sub(r"Reply-To:.*", "", text)
    text = re.sub(r"Subject:.*", "", text)
    text = re.sub(r"[^\x00-\x7F]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    vector = email_vectorizer.transform([text])
    prediction = email_model.predict(vector)[0]
    confidence = max(email_model.predict_proba(vector)[0])

    return jsonify({
        "type": "email",
        "result": int(prediction),
        "message": "Phishing" if prediction == 1 else "Safe",
        "confidence": round(float(confidence), 3)
    })


@app.route("/")
def home():
    return "Phishing AI Service Running 🚀"


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5001))
    )