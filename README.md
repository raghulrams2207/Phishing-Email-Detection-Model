# 📧 Phishing Email Detection Model

A Machine Learning-based web application that detects whether an email is **Phishing** or **Safe** using Natural Language Processing (NLP).

---

## 🚀 Features

* Classifies emails as **Phishing ⚠️** or **Safe ✅**
* Uses **Naive Bayes algorithm**
* Text processing using **CountVectorizer**
* Simple and clean **web interface**
* Real-time prediction

---

## 🛠️ Technologies Used

* Python (Flask)
* Scikit-learn
* Pandas
* HTML, CSS, JavaScript

---

## 📁 Project Structure

phishing-email-detector/
│
├── app.py
├── model.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── model/
│   └── phishing_model.pkl

---

## ▶️ How to Run

1. Clone the repository:

```
git clone https://github.com/your-username/phishing-email-detector.git
cd phishing-email-detector
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Train the model:

```
python train_model.py
```

4. Run the application:

```
python app.py
```

5. Open browser:

```
http://127.0.0.1:5000/
```

---

## 🔍 How It Works

* User enters email content
* Text is converted into numerical features using **CountVectorizer**
* Model predicts whether it is phishing or safe

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.
Do not use it for real-world security decisions without further improvements.

---

## 👨‍💻 Author

**Raghulram**
