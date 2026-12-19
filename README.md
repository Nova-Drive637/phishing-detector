# 🛡️ Phishing Email Detection System

An AI-powered web application that detects whether an email is **Safe** or **Phishing / Suspicious** using Machine Learning and rule-based security checks.

🌐 **Live Demo:** [https://phishing-detector-3ko1.onrender.com](https://phishing-detector-3ko1.onrender.com)

---

## 🚀 Features
- **Machine Learning Prediction:** TF-IDF + Logistic Regression model trained on 18,634 emails (**96.38% accuracy**).
- **Suspicious Keyword Detection:** Checks 15 common phishing keywords (`urgent`, `verify`, `password`, `click here`, `suspended`, etc.).
- **Link Security Checks:** Flags raw IP address links (`http://192.168.x.x`) and URL shorteners (`bit.ly`, `tinyurl.com`, `t.co`).
- **Modern UI:** Dark glassmorphism responsive interface that works on desktop and mobile.
- **Async JavaScript:** Analyzes emails without reloading the page (`fetch` API).
- **One-Click Samples:** "Try Fake Email" and "Try Genuine Email" buttons for quick demo/testing.

---

## 🛠️ Tech Stack
| Layer | Technologies |
|---|---|
| **Backend** | Python 3, Flask, scikit-learn, pandas, joblib, gunicorn |
| **Machine Learning** | TF-IDF Vectorizer, Logistic Regression |
| **Frontend** | HTML5, CSS3, JavaScript (Fetch API, DOM manipulation) |
| **Deployment** | Render (Cloud Hosting), Git & GitHub |

---

## 📊 Model Details
- **Dataset:** Kaggle Phishing Email Dataset (`Phishing_Email.csv`)
- **Total Emails:** 18,634 (Safe: 11,322 | Phishing: 7,312)
- **Vectorization:** `TfidfVectorizer(max_features=5000, ngram_range=(1,2))`
- **Classifier:** `LogisticRegression(max_iter=1000)`
- **Accuracy:** **96.38%**

---

## 📁 Project Structure
```text
phishing-detector/
├── app.py               # Flask backend & API routes
├── train_model.py       # ML model training script
├── model.pkl            # Trained model
├── vectorizer.pkl       # Trained TF-IDF vectorizer
├── requirements.txt     # Dependencies for deployment
├── .gitignore           # Ignored files (emails.csv, cache)
├── templates/
│   └── index.html       # Frontend UI + JS logic
└── static/
    └── style.css        # Responsive dark theme CSS