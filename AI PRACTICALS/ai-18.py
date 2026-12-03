from transformers import pipeline

# Load the pre-trained GPT-2 text generation model
generator = pipeline("text-generation", model="gpt2")

# Complete the incomplete sentence
result = generator(
    "Python is",
    max_length=50,
    num_return_sequences=1
)

# Display the completed sentence
print(result[0]["generated_text"])
