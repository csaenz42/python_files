# Immutable lists are called tuples in Python. They cannot be modified after creation.
# A tuple is differentiated from a list by using parentheses instead of square brackets.
# For example, a tuple can be defined as:
# dimensions = (200, 50)

dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])

# Trying to modify a tuple will result in an error:
# dimensions[0] = 250  # This will raise a TypeError

dimensions = (200, 50)
# dimensions[0] = 250  # This will raise a TypeError
print(dimensions)
# The above code will raise a TypeError because tuples are immutable.

# If you need to change the values of a tuple, you must create a new tuple with the desired values.
new_dimensions = (250, 50)
print(new_dimensions)

print("\nOriginal dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100) # This overwrites the previous tuple with new values.
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)