# Program 13: Text Paraphrasing using Hugging Face

# if already installed then skip this command : py -m pip install transformers==4.46.3 torch sentencepiece

# py "C:\Users\DC\OneDrive\Desktop\ai-13.py"  - to run program

from transformers import pipeline

print("Loading paraphrasing model... Please wait.")

# Load pre-trained paraphrasing model
paraphraser = pipeline(
    "text2text-generation",
    model="humarin/chatgpt_paraphraser_on_T5_base"
)

# Input text
text = "Python is an easy programming language."

# Generate paraphrased text
result = paraphraser(
    text,
    max_length=100,
    do_sample=False
)

# Display result
print("\nOriginal Text:", text)
print("Paraphrased Text:", result[0]["generated_text"])
