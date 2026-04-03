from flask import Flask, render_template, request
import pickle
from utils import extract_features
import webbrowser
import os

app = Flask(__name__)

#load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form["url"]

        features = extract_features(url)
        prediction = model.predict([features])

        if prediction[0] == -1:
            result = "⚠️ Phishing Website"
            color = "red"
        else:
            result = "✅ Legitimate Website"
            color = "lightgreen"
        
        #extra rule-based warning
        if any(word in url for word in ["login", "bank", "secure"]):
            result += "(⚠️ Suspicious Keywords Found)"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        webbrowser.open("http://127.0.0.1:5000/")
    app.run(host="0.0.0.0", port=10000)