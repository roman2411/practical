# Write a Python program to split a string into individual words and then join them
# using a specified separator.


text = input("Enter text: ")
another_var=input("Enter separator: ")

words = text.split()
print(words)

joined = another_var.join(words)
print(joined)
