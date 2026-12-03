# Find a specified word in a string and replace it with another word

text = input("Enter a string: ")
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")

new_text = text.replace(old_word, new_word)

print("Updated string:", new_text)
