from transformers import pipeline

# Load pre-trained zero-shot classification model
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

# News article
article = input("Enter a news article: ")

# Categories
categories = ["Sports", "Business", "Technology", "Politics"]

# Classify the article
result = classifier(article, categories)

# Display result
print("\nNews Category:", result["labels"][0])
print("Confidence:", round(result["scores"][0], 4))


# Input: Apple has announced a new smartphone with an advanced processor and improved camera technology.

# Output:

# News Category: Technology
# Confidence: 0.95

# Input: The Indian cricket team won the final match by five wickets.

# Output:

# News Category: Sports
# Confidence: 0.98
