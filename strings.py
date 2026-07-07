print("Strings intro")

# Accessing the string charactr by using indexing
s = "Codegnan"
print(s[0])
print(s[-1],s[-5], s[6])
# print(s[100]) # IndexError: string index out of range

# string slicing
print("String Slicing")
print(s[:])
print(s[:5])
print(s[-1:-5:-1])
print(s[-2:-6])
print(s[4:-1])
print(s[::-1])
print(s[:-5:-1])
print(s[-3::-1])

# string immutable
"""s[0] = 'Z'
print(s)"""

# string operations
print("String concatenation")
s1 = "Code"
s2 = "gnan"
print(s1 +" " + s2)
print(s1 + s1)
print(s1 + s1 + s1)
print(s1 * 10)


# type(obj): This functions returns the object datatype
print(type(s))
