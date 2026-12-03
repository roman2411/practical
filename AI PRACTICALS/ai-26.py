# Install required libraries:
# pip install transformers torch

from transformers import pipeline

# Load the pre-trained spam detection model
classifier = pipeline(
    "text-classification",
    model="mrm8488/bert-tiny-finetuned-sms-spamdetection"
)

# Input email message
email = """
Congratulations! You have won a free iPhone.
Click the link below to claim your prize.
"""

# Classify the email
result = classifier(email)

# Display the complete result
print("Classification Result:")
print(result)

# Display the predicted category
print("\nEmail Category:", result[0]["label"])

# Display confidence score
print("Confidence Score:", result[0]["score"])
