# 

# \# IMDB Sentiment Classifier - Week 2

# 

# \## Project Overview

# An improved Machine Learning model that classifies IMDB movie reviews as Positive or Negative using TF-IDF features and Natural Language Processing.

# 

# This project builds on the Week 1 baseline sentiment classifier and evaluates multiple machine learning models to improve prediction performance.

# 

# \## Dataset

# \- IMDB Dataset of 50K Movie Reviews

# \- Total Reviews: 50,000

# \- Positive Reviews: 25,000

# \- Negative Reviews: 25,000

# \- Training Reviews: 40,000

# \- Testing Reviews: 10,000

# 

# \## Technologies

# \- Python

# \- Pandas

# \- NumPy

# \- Scikit-learn

# \- Matplotlib

# \- Seaborn

# \- TF-IDF Vectorizer

# \- Logistic Regression

# \- Multinomial Naive Bayes

# \- Joblib

# 

# \## Methodology

# 

# 1\. Load the IMDB dataset.

# 2\. Clean and preprocess movie reviews.

# 3\. Encode sentiment labels.

# 4\. Split the dataset into training and testing sets.

# 5\. Apply TF-IDF Unigram vectorization.

# 6\. Apply TF-IDF Unigram and Bigram vectorization.

# 7\. Train Logistic Regression models.

# 8\. Train Multinomial Naive Bayes model.

# 9\. Compare three machine learning variations.

# 10\. Evaluate models using accuracy, precision, recall and F1 score.

# 11\. Generate a confusion matrix.

# 12\. Extract the top 15 positive and negative words.

# 13\. Analyse five incorrect predictions.

# 14\. Save and reload the best machine learning pipeline.

# 

# \## Model Comparison

# 

# Three machine learning variations were evaluated using the same train-test split.

# 

# | Model | Accuracy | Precision | Recall | F1 Score |

# |---|---:|---:|---:|---:|

# | TF-IDF Unigrams + Logistic Regression | 90.07% | 89.25% | 91.29% | 90.26% |

# | TF-IDF Unigrams + Bigrams + Logistic Regression | 90.67% | 89.83% | 91.88% | 90.85% |

# | TF-IDF + Multinomial Naive Bayes | 88.09% | 88.05% | 88.35% | 88.20% |

# 

# \## Best Model

# 

# TF-IDF Unigrams + Bigrams + Logistic Regression

# 

# \- Accuracy: 90.67%

# \- Precision: 89.83%

# \- Recall: 91.88%

# \- F1 Score: 90.85%

# 

# The TF-IDF Unigrams + Bigrams Logistic Regression model achieved the highest accuracy and F1 score among the three evaluated models.

# 

# \## Precision and Recall

# 

# \### Precision

# Precision measures the percentage of reviews predicted as positive that were actually positive.

# 

# A high precision means the model makes fewer false positive predictions.

# 

# \### Recall

# Recall measures the percentage of all actual positive reviews correctly identified by the model.

# 

# A high recall means the model successfully identifies more of the actual positive reviews.

# 

# \### F1 Score

# F1 Score is the harmonic mean of precision and recall. It provides a combined measure of both metrics.

# 

# \## Model Evaluation

# 

# The best model was evaluated using:

# 

# \- Accuracy

# \- Precision

# \- Recall

# \- F1 Score

# \- Classification Report

# \- Confusion Matrix

# 

# \## Important Visualizations

# 

# \### 1. Confusion Matrix

# `week2\_confusion\_matrix.png`

# 

# Shows the correct and incorrect predictions made by the best model.

# 

# \### 2. Top Positive and Negative Words

# `week2\_top\_words.png`

# 

# Visualizes the 15 most positive and 15 most negative words based on model coefficients.

# 

# \## Error Analysis

# 

# Five incorrectly classified reviews were examined.

# 

# The analysis helps identify limitations involving:

# \- Sarcasm

# \- Mixed opinions

# \- Complex sentence structures

# \- Context-dependent meanings

# \- Movie-specific expressions

# 

# The results are saved in `week2\_wrong\_predictions.csv`.

# 

# \## Project Files

# 

# \- `week2\_sentiment.py` – Complete Week 2 implementation.

# \- `sentiment\_pipeline.joblib` – Saved best machine learning pipeline.

# \- `week2\_model\_comparison.csv` – Model comparison results.

# \- `week2\_confusion\_matrix.png` – Confusion matrix visualization.

# \- `week2\_top\_words.png` – Positive and negative word visualization.

# \- `week2\_wrong\_predictions.csv` – Five incorrect prediction examples.

# \- `README.md` – Project documentation.

# \- `requirements.txt` – Required Python libraries.

# 

# \## How to Run

# 

# \### 1. Install Dependencies

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 2. Place the Dataset

# 

# Download the IMDB Dataset of 50K Movie Reviews from Kaggle and place the CSV file inside the `data` folder if it is not already available.

# 

# \### 3. Run the Python Script

# 

# ```bash

# python week2\_sentiment.py

# ```

# 

# \## Dataset Source

# 

# \[Kaggle – IMDB Dataset of 50K Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)

# 

# \## Internship

# 

# SkillMe Remote Machine Learning Internship – Week 2

# 

# Project: NeuroNLP – Semantic Text Intelligence \& Sentiment Studio



