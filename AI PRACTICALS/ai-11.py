# Program 11: Hugging Face Text Summarization

# Install required libraries first:
# "C:\Users\DC\AppData\Local\Programs\Python\Python311\python.exe" -m pip install transformers torch sentencepiece

# py -m pip install transformers torch sentencepiece

# py -m pip uninstall transformers -y

# py -m pip install transformers==4.46.3 torch sentencepiece

# py -c "import transformers; print(transformers.__version__)" - to check version

# py "C:\Users\DC\OneDrive\Desktop\11.py" - to run

from transformers import pipeline

# Load the pre-trained summarization model
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

# Input English paragraph
text = """
Artificial Intelligence is transforming the world by enabling machines to
perform tasks that normally require human intelligence. It is used in many
areas such as healthcare, education, banking, transportation, and business.
AI systems can analyze large amounts of data, recognize patterns, and make
predictions. With continued development, Artificial Intelligence is expected
to play an increasingly important role in our daily lives.
"""

# Generate summary
result = summarizer(
    text,
    max_length=60,
    min_length=20,
    do_sample=False
)

# Display the summary
print("Summary:")
print(result[0]["summary_text"])
