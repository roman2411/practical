# Write a Python program to remove all punctuation characters from a given string

import string

text = input("Enter a string: ")

result = text.translate(str.maketrans('', '', string.punctuation))

print("String without punctuation:", result)




# string.punctuation contains punctuation characters such as:

# !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

# str.maketrans('', '', string.punctuation)

# This creates a translation table that tells Python:

# "Delete all characters found in string.punctuation."
