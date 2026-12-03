# pip install transformers torch sentencepiece

from transformers import pipeline

# Load pre-trained T5 model
simplifier = pipeline("text2text-generation", model="t5-small")

# Complex sentence
text = "simplify: The physician administered medication."

# Simplify the sentence
result = simplifier(text)

# Display simplified sentence
print(result[0]["generated_text"])

# transformers provides pre-trained NLP models.
# pipeline("text2text-generation") creates a text-generation pipeline.
# t5-small is a pre-trained T5 (Text-to-Text Transfer Transformer) model.
# "simplify:" instructs the model to simplify the input.
# result[0]["generated_text"] extracts and prints the generated simplified text.
