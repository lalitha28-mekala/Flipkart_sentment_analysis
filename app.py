import streamlit as st
import pickle
import re
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# load model
model = pickle.load(open("model.pkl", "rb"))

# preprocessing setup
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

def normalize_text(text):
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words]
    return " ".join(words)

# UI
st.title("🛍️ Flipkart Review Sentiment Analysis")

review = st.text_area("Enter your review:")

if st.button("Predict"):
    if review:
        cleaned = clean_text(review)
        normalized = normalize_text(cleaned)

        result = model.predict([normalized])

        if result[0] == 1:
            st.success("Positive 😊")
        else:
            st.error("Negative 😞")