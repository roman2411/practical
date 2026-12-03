# Install required libraries first:
# pip install transformers torch sentencepiece

from transformers import pipeline

# Load the pre-trained FLAN-T5 model
generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

# Short paragraph
text = "Expand: AI helps doctors."

# Generate the expanded paragraph
result = generator(text, max_length=100)

# Display the result
print("Expanded Paragraph:")
print(result[0]["generated_text"])
