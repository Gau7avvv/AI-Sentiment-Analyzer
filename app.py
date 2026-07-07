from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    review = request.form["review"]

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)[0]
    probability = model.predict_proba(review_vector)[0]

    if prediction == 1:
        sentiment = "Positive 😊"
        confidence = round(probability[1] * 100, 2)
    else:
        sentiment = "Negative 😔"
        confidence = round(probability[0] * 100, 2)

    return render_template(
        "index.html",
        review=review,
        sentiment=sentiment,
        confidence=confidence,
    )

if __name__ == "__main__":
    app.run(debug=True)