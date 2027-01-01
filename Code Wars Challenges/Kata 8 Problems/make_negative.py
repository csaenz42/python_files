def make_negative(number):
    if number >= 1:
        return number * -1
    elif number <= -1:
        return number 
    else:
        return 0


print(make_negative(5))
print(make_negative(-6))
print(make_negative(-9))
print(make_negative(0))

def make_negative(number):
    if number > 0:
        return -number
    return number

print(make_negative(5))
print(make_negative(-6))
print(make_negative(-9))
print(make_negative(0))