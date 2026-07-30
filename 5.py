# Program to create and manipulate lists using indexing, slicing, and list comprehensions

numbers = [10, 20, 30, 40, 50]

print("Original List:", numbers)
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])
print("Sliced List:", numbers[1:4])

squares = [x * x for x in numbers]

print("Squares List:", squares)
