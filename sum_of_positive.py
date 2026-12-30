# You get an array of numbers, return the sum of all of the positives ones.

def positive_sum(arr):
    positive_numbers = 0 # Running total of added positive numbers from given list.

    for a in arr: # loop through given list
        if a >= 0: # a is the current value in the list given and we are checking to see if it is greater than or equal to 0
            positive_numbers = positive_numbers + a # if it is I want to add it to the running total from the given list and store it in the counter.
    return positive_numbers # I want to return the sum of all of the positive numbers in the list 


print(positive_sum([-1, 4, 6, 8, -9]))
print(positive_sum([-1, -2, -3])) 
print(positive_sum([]))