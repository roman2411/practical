# Program 12: Machine Translation Pipeline
# English to Hindi Translation using Hugging Face

# py -m pip install transformers torch sentencepiece - optional

# py -m pip install transformers==4.46.3 torch sentencepiece

# sacremoses warning solve command - py -m pip install sacremoses

# py "C:\Users\DC\OneDrive\Desktop\12.py" - to run 

from transformers import pipeline

print("Loading translation model... Please wait.")

translator = pipeline(
    "translation",
    model="Helsinki-NLP/opus-mt-en-hi"
)

text = "hello how are you"

result = translator(text)

print("English:", text)
print("Hindi:", result[0]["translation_text"])
