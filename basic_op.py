# Your task is to create a function that does four basic mathematical operations.

# The function should take three arguments - operation(string/char), value1(number), value2(number).
# The function should return result of numbers after applying the chosen operation.
# Examples(Operator, value1, value2) --> output

def basic_op(operator, value1, value2): # The operator in this problem is a string. The function needs to recognize it as a mathematical operator not a string.  
    if operator == '+': # remember that == is a comparison.  We are comparing the variable operator text and associating it to return a specific mathematical operation.
        return value1 + value2
    elif operator == '-':
        return value1 - value2
    elif operator == '*':
        return value1 * value2
    elif operator == '/':
        return value1 / value2


    #your code here

print(basic_op('+', 4, 7)) # I am seeing two different data types.  A string that should be recognized as a mathematical operator and two integers. 
print(basic_op('-', 15, 18))
print(basic_op('*', 5, 5))
print(basic_op('/', 49, 7))