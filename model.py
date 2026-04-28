import pickle

def load_model():
    with open("model/phishing_model.pkl", "rb") as f:
        model, vectorizer = pickle.load(f)
    return model, vectorizer


def predict(text):
    model, vectorizer = load_model()
    X = vectorizer.transform([text])
    result = model.predict(X)[0]
    return "Phishing ⚠️" if result == 1 else "Safe ✅"