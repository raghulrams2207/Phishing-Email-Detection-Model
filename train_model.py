import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
import pickle

# Sample dataset (you can expand later)
data = {
    "text": [
        "Click this link to win money",
        "Your account has been suspended",
        "Update your bank details now",
        "Meeting at 5pm today",
        "Project submission is due tomorrow",
        "Let's catch up for lunch"
    ],
    "label": [1, 1, 1, 0, 0, 0]  # 1 = phishing, 0 = safe
}

df = pd.DataFrame(data)

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["text"])
y = df["label"]

model = MultinomialNB()
model.fit(X, y)

# Save model
with open("model/phishing_model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("Model trained and saved!")