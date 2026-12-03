# Search for a specified word in a given string

text = input("Enter a string: ")
word = input("Enter the word to search: ")

if word in text:
    print("Found")
else:
    print("Not Found")
