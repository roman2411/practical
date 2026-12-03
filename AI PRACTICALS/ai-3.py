# Format and display variables within a string

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"My name is {name} and I am {age} years old.")

print("My name is {} and I am {} years old.".format(name, age))
