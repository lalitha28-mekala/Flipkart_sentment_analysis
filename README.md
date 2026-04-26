# Flipkart Sentiment Analysis

## 📌 Project Overview
This project performs sentiment analysis on Flipkart product reviews and classifies them as positive or negative.

## 🎯 Objective
- Classify customer reviews
- Identify customer pain points from negative reviews

## 📊 Dataset
- 8518 reviews of YONEX MAVIS 350 Shuttle
- Features: Review Text, Rating, Title, etc.

## 🧹 Data Preprocessing
- Text cleaning (remove special characters, stopwords)
- Lemmatization
- TF-IDF vectorization

## 🤖 Models Used
- Logistic Regression
- Naive Bayes
- Random Forest

## 📈 Evaluation
- Metric: F1 Score

## 🌐 Deployment
- Streamlit app
- AWS EC2 deployment

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
