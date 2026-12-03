from transformers import pipeline

# Load pre-trained Named Entity Recognition model
ner = pipeline(
    "ner",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

# Input paragraph
text = input("Enter an English paragraph: ")

# Perform Named Entity Recognition
result = ner(text)

# Display extracted entities
print("\nExtracted Entities:")

for entity in result:
    print(
        "Entity:", entity["word"],
        "| Type:", entity["entity_group"],
        "| Confidence:", round(entity["score"], 4)
    )




# Input: Elon Musk founded SpaceX in the United States on June 28, 2002.

# Output:

# Extracted Entities:
# Entity: Elon Musk | Type: PER | Confidence: 0.99
# Entity: SpaceX | Type: ORG | Confidence: 0.98
# Entity: United States | Type: LOC | Confidence: 0.99
# Entity: June 28, 2002 | Type: DATE | Confidence: 0.95
