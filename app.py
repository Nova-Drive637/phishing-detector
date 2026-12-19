from flask import Flask, render_template, request, jsonify
import joblib
import re
import os

app = Flask(__name__)

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

SUSPICIOUS_KEYWORDS = [
    "urgent", "verify", "password", "click here", "suspended",
    "confirm", "account", "login", "security alert", "immediately",
    "update", "bank", "limited time", "act now", "winner"
]

SUSPICIOUS_URL_PATTERNS = [
    (r"http://\d+\.\d+\.\d+\.\d+", "Raw IP address link (no domain name)"),
    (r"bit\.ly|tinyurl\.com|t\.co", "URL shortener detected"),
]

def check_links(text):
    flags = []
    for pattern, msg in SUSPICIOUS_URL_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            flags.append(msg)
    return flags

def check_keywords(text):
    found = []
    lower = text.lower()
    for kw in SUSPICIOUS_KEYWORDS:
        if kw in lower:
            found.append(kw)
    return found

def analyze_text(email_text):
    vec = vectorizer.transform([email_text])
    pred = model.predict(vec)[0]
    prob = model.predict_proba(vec)[0].max()

    label = "Phishing / Suspicious" if pred == 1 else "Safe"
    confidence = round(prob * 100, 1)

    return {
        "label": label,
        "is_phishing": bool(pred == 1),
        "confidence": confidence,
        "link_flags": check_links(email_text),
        "keyword_flags": check_keywords(email_text),
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    email_text = ""
    if request.method == "POST":
        email_text = request.form.get("email", "")
        result = analyze_text(email_text)

    return render_template("index.html", result=result, email_text=email_text)

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(silent=True) or {}
    email_text = data.get("email", "")
    if not email_text.strip():
        return jsonify({"error": "Empty email text"}), 400
    return jsonify(analyze_text(email_text))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))