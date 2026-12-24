original = "Python"
reversed_str = ""

index = len(original) - 1

while index >= 0:
    reversed_str += original[index]
    index -= 1

print("Original string:", original)
print("Reversed string:", reversed_str)
