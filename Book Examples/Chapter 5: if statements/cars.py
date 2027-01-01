# if statements let you respond to special situations correctly.
# In this example, we check each car in the list and print it in uppercase if it's a BMW, otherwise we print it with the first letter capitalized.
# Note about = and == operators:
# = reads as "... is set to..."   This one stores a value
# == reads as "... is equal to?..."    This one asks the question of whether two values are the same; True or False.

cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

car = 'Audi' # We have said that this "car...is set to Audi" 
car == 'audi' # This is comparing "audi" to "Audi" and will return false and not doing anything.
# This would be False.

car = 'Audi'
car.lower() == 'audi'
# This would return True because we have used the method .lower() to temporarily lower the case of the assigned variable 
# check if it would then be True. 

