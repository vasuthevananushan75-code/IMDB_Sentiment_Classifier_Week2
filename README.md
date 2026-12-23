# IMDB Sentiment Classifier - Week 2

## Project Overview
An improved IMDB Movie Review Sentiment Classifier using TF-IDF and machine learning.

This repository includes both Week 1 and Week 2 development.

## Week 1 - Baseline Model
- Text preprocessing
- CountVectorizer
- Logistic Regression
- Test Accuracy: 87.55%

## Week 2 - Improved Model
- TF-IDF Unigrams
- TF-IDF Bigrams
- Logistic Regression
- Multinomial Naive Bayes
- Precision, Recall and F1 Score
- Confusion Matrix
- Top Positive and Negative Words
- Five Incorrect Prediction Analysis

## Model Comparison

| Model | Accuracy |
|---|---:|
| TF-IDF + Logistic Regression | 90.07% |
| TF-IDF + Bigrams + Logistic Regression | 90.67% |
| TF-IDF + Multinomial Naive Bayes | 88.09% |

## Best Model
TF-IDF Unigrams + Bigrams + Logistic Regression

- Accuracy: 90.67%
- Precision: 89.83%
- Recall: 91.88%
- F1 Score: 90.85%

## Technologies
Python, Pandas, Scikit-learn, Matplotlib, Seaborn, Joblib.

## How to Run

Install dependencies:

pip install -r requirements.txt

Run Week 1:

python sentiment_classifier.py

Run Week 2:

python week2_sentiment.py

## Dataset
IMDB Dataset of 50K Movie Reviews.

Dataset source:
https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews

## Internship
SkillMe Remote Machine Learning Internship - Week 1 and Week 2.
