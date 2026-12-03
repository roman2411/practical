from transformers import pipeline

# Load pre-trained sentiment analysis model
classifier = pipeline("sentiment-analysis")

# Enter an English movie review
review = input("Enter a movie review: ")

# Predict sentiment
result = classifier(review)

# Display result
label = result[0]["label"]
score = result[0]["score"]

print("\nMovie Review Sentiment:")
print("Sentiment:", label)
print("Confidence:", round(score, 4))



# Input:

# I love this movie. The story is amazing and the acting is excellent.
