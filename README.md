# 📧 Email Spam Detection Web App

A machine-learning based web application built using **Flask**,
**NLTK**, **TF-IDF**, and **Naive Bayes** to classify messages as
**Spam** or **Not Spam**.

## Features

-   Classifies text messages as **Spam** or **Ham (Not Spam)**\
-   Uses **TF-IDF Vectorizer** for text preprocessing\
-   Machine-learning model using **Multinomial Naive Bayes**\
-   Flask-based user-friendly web interface\
-   Easily deployable on Render / Railway / Localhost

##  Project Structure

    Email-Spam-Detector/
    │
    ├── app.py
    ├── vectorizer.pkl
    ├── model.pkl
    ├── requirements.txt
    ├── README.md
    └── templates/
        └── index.html

##  Machine Learning Model

The dataset is cleaned, tokenized, stemmed, stopwords removed, and then
transformed using:

-   TfidfVectorizer\
-   MultinomialNB (Naive Bayes) as classifier

Accuracy achieved: *85--97% depending on dataset.*

## Installation & Setup

### 1️⃣ Clone this Repository

    git clone https://github.com/your-username/Email-Spam-Detector.git
    cd Email-Spam-Detector

### 2️⃣ Install Dependencies

    pip install -r requirements.txt

### 3️⃣ Run the Flask App

    python app.py

### 4️⃣ Open in Browser

    http://127.0.0.1:5000/

## requirements.txt

    Flask
    scikit-learn
    numpy
    pandas
    nltk

## Screenshots

(Add screenshots after running your app)

    /screenshots
     ├── home_page.png
     ├── result_page.png

## How It Works

1.  User enters a message\
2.  The message is preprocessed (cleaning + stemming)\
3.  Converted to TF-IDF vector\
4.  Model predicts Spam / Not Spam\
5.  Output displayed on the webpage

## Tech Stack

-   Python
-   Flask
-   NLTK
-   Scikit-learn
-   HTML / CSS (Jinja Templates)


