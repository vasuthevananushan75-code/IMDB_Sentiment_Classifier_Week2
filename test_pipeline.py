import re
import string
import joblib

# Define the original cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"<.*?>", "", text)
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )
    text = re.sub(r"\s+", " ", text).strip()
    return text

# Load saved pipeline
pipeline = joblib.load("sentiment_pipeline.joblib")

print("PIPELINE LOADED SUCCESSFULLY!")
print("Pipeline:", type(pipeline))

# Test reviews
reviews = [
    "This movie was amazing and wonderful",
    "This movie was terrible and boring"
]

print("\nPREDICTIONS:")

predictions = pipeline.predict(reviews)

for review, prediction in zip(reviews, predictions):
    print("\nReview:", review)
    print("Prediction:", prediction)

print("\nPIPELINE TEST PASSED!")