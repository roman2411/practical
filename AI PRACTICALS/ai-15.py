# py -m pip install transformers torch sentencepiece
# py -m pip install transformers==4.46.3 torch sentencepiece

from transformers import pipeline

# Load the pre-trained grammar correction model
corrector = pipeline(
    "text2text-generation",
    model="vennify/t5-base-grammar-correction"
)

# Input paragraph
text = "grammar: He go to school yesterday."

# Correct grammatical errors
result = corrector(text)

# Display the corrected text
print("Original Text:", text)
print("Corrected Text:", result[0]["generated_text"])
