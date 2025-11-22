from flask import Flask, render_template, request
import pickle
import nltk
import string
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

app = Flask(__name__)

ps = PorterStemmer()

# -----------------------------------
# Preprocessing Function
# -----------------------------------
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english'):
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)


# -----------------------------------
# Load vectorizer + model
# -----------------------------------
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("model.pkl", "rb"))


# -----------------------------------
# Routes
# -----------------------------------
@app.route("/")
def home():
    return render_template("index.html")     # we will create this page


@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":
        input_sms = request.form["message"]

        # 1. Transform text
        transformed_sms = transform_text(input_sms)

        # 2. Vectorize
        vector_input = vectorizer.transform([transformed_sms])

        # 3. Predict
        result = model.predict(vector_input)[0]

        # 4. Send result to frontend
        if result == 1:
            prediction = "Spam"
        else:
            prediction = "Not Spam"

        return render_template("index.html", prediction=prediction, message=input_sms)


# -----------------------------------
# Run
# -----------------------------------
if __name__ == "__main__":
    app.run(debug=True)
