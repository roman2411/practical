# Sort the words of a given string in alphabetical order

text = input("Enter a string: ")

words = text.split()
words.sort()

print("Words in alphabetical order:", words)
print("Sorted string:", " ".join(words))
