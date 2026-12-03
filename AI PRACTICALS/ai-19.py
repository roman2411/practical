from transformers import pipeline

# Load the pre-trained question-answering model
qa = pipeline("question-answering")

# Ask a question based on the given passage
result = qa(
    question="What is the capital of France?",
    context="Paris is the capital of France."
)

# Display the answer
print(result["answer"])
