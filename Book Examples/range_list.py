numbers = list(range(1,5)) # This stops before the last element listed 5. 
print(numbers)

even_numbers = (list(range(2, 13, 2)))
print(even_numbers)

squares = [] # Empty list
for value in range(1, 11): # This sets a range between 1-11 stopping before the 11th value.
    square = value ** 2 # This is taking the temporary variable of "value" and assigning it to the value "square" and the multiplying each temp value by 2.
    squares.append(square) # This appends the variable back to the blank list to save the value as the for loop iterates and completes.
    
print(squares)

numbers = []
for value in range(1, 1000001):
    numbers.append(value)

print(min(numbers))
print(max(numbers))
print(sum(numbers))

odd_numbers = []
for number in range(1, 20, 2):
    odd_numbers.append(number)
print(odd_numbers)
    
threes_numbers = []
for number in range(3, 30):
    multiple_of_threes = number ** 3
    threes_numbers.append(multiple_of_threes)
print(threes_numbers)

cubes = []
for number in range(1, 11): # This give an inclusive range up to 10.
    cubes.append(number ** 3) # This takes the given number in the range and then multiplies it by itself 3 times and then appends the new number to the list.
print(cubes)

cubed = [value**3 for value in range(1, 11)]  # This is called list comprehension. A list comprehension allows you to generate a list of information in one line.
print(cubed)