from sys import getsizeof

value = int(input("Enter a value: "))

print("Data Type:", type(value))
print("Memory Address:", id(value))
print("Size in Bytes:", getsizeof(value))