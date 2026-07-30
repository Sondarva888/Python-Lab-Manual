# Program to demonstrate string operations including slicing, formatting, and built-in string functions

text = input("Enter a string: ")

print("Original String:", text)
print("First 5 characters:", text[:5])
print("Last 5 characters:", text[-5:])

print("Formatted String: My name is {}".format(text))

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Length:", len(text))
print("Replace 'a' with '@':", text.replace("a", "@"))
print("Count of 'a':", text.count("a"))
