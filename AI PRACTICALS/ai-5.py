# Remove all occurrences of a specified word from a string

text = input("Enter a string: ")
word = input("Enter the word to remove: ")

words = text.split()

filtered = [word_item for word_item in words if word_item != word]

print("Updated string:", " ".join(filtered))
