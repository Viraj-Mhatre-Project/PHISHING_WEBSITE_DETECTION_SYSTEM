from flask import Flask, render_template, request
import joblib
import re
from urllib.parse import urlparse

app = Flask(__name__)

# Load retrained URL-based model
model = joblib.load("../model/phishing_url_model.pkl")


def extract_features(url):
    parsed = urlparse(url)
    hostname = parsed.hostname if parsed.hostname else ""

    features = [
        url.count("."),                 # NumDots
        len(url),                       # UrlLength
        url.count("-"),                 # NumDash
        1 if "@" in url else 0,          # AtSymbol
        1 if re.search(r"\d+\.\d+\.\d+\.\d+", url) else 0,  # IpAddress
        hostname.count(".") if hostname else 0,             # SubdomainLevel
        0 if url.startswith("https") else 1                 # NoHttps
    ]

    return features


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None

    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)

        # Prediction
        result = model.predict([features])[0]

        # Confidence score
        proba = model.predict_proba([features])[0]
        confidence = round(max(proba) * 100, 2)

        if result == 1:
            prediction = "Phishing Website Detected"
        else:
            prediction = "Legitimate Website"

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence
    )


if __name__ == "__main__":
    app.run(debug=True)
