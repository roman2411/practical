# py -m pip install keybert sentence-transformers

from keybert import KeyBERT

kw_model = KeyBERT()

text = "Artificial Intelligence and Machine Learning are transforming healthcare."

keywords = kw_model.extract_keywords(
    text,
    top_n=5
)

print("Top 5 Keywords:")
print(keywords)
