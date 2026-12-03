from transformers import pipeline

# Load the pre-trained GPT-2 text generation model
generator = pipeline("text-generation", model="gpt2")

# Generate a paragraph on the given topic
result = generator(
    "Artificial Intelligence",
    max_length=80,
    num_return_sequences=1
)

# Display the generated paragraph
print(result[0]["generated_text"])
