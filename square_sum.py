# Complete the square sum function so that it squares each number passed into it and then sums the results together.
# For example, for [1, 2, 2] it should return 9 because 12+22+22=91^2 + 2^2 + 2^2 = 912+22+22=9.

def square_sum(numbers):
    squared_numbers = []

    for num in numbers:
        squared_numbers.append(num ** 2)
    return sum(squared_numbers)

print(square_sum([4, 2, 6, 7]))

def square_sum(numbers):
    squared_numbers = 0 # Counter starts at zero. Setting it to 0 uses the counter method insteal of empty list so we are adding to it instead of appending to a list.

    for num in numbers: # loop through each item
        squared_numbers = squared_numbers + num ** 2 # REMEBER PEMDAS. Exponent comes first, square num. Then addition, add that to counter. Then save to counter.
        # Add something to the counter. The Right side of "=" is saying square num and add to squared numbers then save to counter squared numbers. 
    return squared_numbers
    # return sum(squared_numbers) Your current function is trying to use a counter method not a list. sum will not work.
    # return squared_numbers = num ** 2   You cannot store and send back at the same time. it will produce a syntax error.  store means "=" send back means "return"
    # REMEMBER = replaces instead of adding. The function sum also needs a list.  Your current function is trying to use a counter method not a list. sum will not work.

print(square_sum([4, 2, 6, 7]))