# Program to create a dictionary and demonstrate dictionary methods and iteration

student = {
    "Name": "Uday",
    "Age": 21,
    "Course": "MCA"
}

print("Dictionary:", student)
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

student.update({"City": "Rajkot"})
print("Updated Dictionary:", student)

print("Dictionary Iteration:")
for key, value in student.items():
    print(key, ":", value)
