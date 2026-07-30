# Program to illustrate the use of tuples and sets with basic operations

t = (10, 20, 30, 40)

print("Tuple:", t)
print("First Element:", t[0])
print("Length of Tuple:", len(t))

s = {10, 20, 30, 40}

print("Set:", s)

s.add(50)
print("After Adding 50:", s)

s.remove(20)
print("After Removing 20:", s)
