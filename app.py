from flask import Flask, render_template, request, jsonify
from model import predict
print("App started...")
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def classify():
    data = request.json
    text = data["text"]

    result = predict(text)

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)