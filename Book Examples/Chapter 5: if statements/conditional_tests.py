# Boolean expression conditional tests. 
# Create at least 10 tests. Have at least 5 tests evaluate to True and another 5 tests evaluate to False.

cars = ['audi', 'bmw', 'subaru', 'toyota', 'mazda']
print(cars)
for car in cars:
    if car == 'subaru':
        print("I predict True.")
    else:
        print("This car is not a Subaru.")

car == 'audi'
print("\nIs car == 'Audi'? I predict False.")
print(car == 'audi')

car == 'mazda'
print("\nIs car == 'mazda'? I predict True.")
print(car == 'mazda')

car == 'bmw'
print("\nIs car == 'BMW'? I predict False.")
print(car == 'bmw')

car == 'toyota'
print("\nIs car == 'toyota'? I predict True.")
print(car == 'toyota')

age = 17
if age >= 18: # This condition only prints something if the condition is True. It will not do anything if it is False.
    print("\nYou are old enough to vote!")
    print("Have you registered to vote yet?")
else: # This provides an alternative action if the first condition is False.
    print("\nSorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")

age = 64
if age < 4: # This is checking to see if the variable age is less than 4.
    price = 0
elif age < 18: # This provides a second condition to test against if the first isn't met. 
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f'\nYour admission cost is ${price}.')
# else statements are not required.  It is better to use an elif statement if you have a specific condition that needs to be met.
# This ensures that your exact parameters are being met.
# else: # This is if all other conditions haven't been met do this action. 
#   print("\nYour admission cost is $40.")

# it is an important distinction to make that if using elif statements, the code will stop running when the first correct condition is met.  
# If you have multiple conditions that need to be checked they should have their own independent if statements so that all conditions are checked regardless if the previous condtions passed or not. 

requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("\nAdding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")