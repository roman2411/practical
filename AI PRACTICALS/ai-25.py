# Install required libraries:
# pip install transformers torch

from transformers import pipeline

# Load the pre-trained zero-shot classification model
classifier = pipeline("zero-shot-classification")

# Input English document
text = """
Python is widely used in Artificial Intelligence, machine learning,
data science, and software development. It provides many libraries
for developing intelligent applications.
"""

# Categories
candidate_labels = [
    "Education",
    "Health",
    "Technology",
    "Business",
    "Sports"
]

# Classify the document
result = classifier(
    text,
    candidate_labels=candidate_labels
)

# Display the complete classification result
print("Classification Result:")
print(result)

# Display the primary topic
print("\nPrimary Topic:", result["labels"][0])

# Display confidence score
print("Confidence Score:", result["scores"][0])
