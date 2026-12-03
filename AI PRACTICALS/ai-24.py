from transformers import pipeline

# Load the pre-trained FLAN-T5 model
rewriter = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

# Input paragraph
text = """
Send me the report as soon as possible. I need to check it before
the meeting tomorrow.
"""

# Prompt the model to rewrite the paragraph formally
prompt = "Rewrite the following text in a formal writing style: " + text

# Generate the rewritten text
result = rewriter(
    prompt,
    max_length=200,
    do_sample=False
)

# Display the original and formal versions
print("Original Text:")
print(text)

print("\nFormal Version:")
print(result[0]["generated_text"])
