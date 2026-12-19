import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("Loading dataset...")
df = pd.read_csv("emails.csv")
print("Columns:", df.columns.tolist())

# Auto-detect text and label columns
text_col = "Email Text" if "Email Text" in df.columns else "text"
label_col = "Email Type" if "Email Type" in df.columns else "label"

df = df.dropna(subset=[text_col, label_col]).copy()

X_raw = df[text_col].astype(str)
y = df[label_col].apply(lambda x: 1 if "Phishing" in str(x) else 0)

print(f"Total emails: {len(df)} | Phishing: {y.sum()} | Safe: {(y == 0).sum()}")

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X_raw, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF vectorization
print("Vectorizing text...")
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    stop_words="english"
)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
print("Training model...")
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# Evaluate
preds = model.predict(X_test_vec)
print("Accuracy:", round(accuracy_score(y_test, preds) * 100, 2), "%")
print(classification_report(y_test, preds, target_names=["Safe", "Phishing"]))

# Save
joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
print("Saved model.pkl and vectorizer.pkl successfully!")