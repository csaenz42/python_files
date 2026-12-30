#Example 1 - Pre populated list.

requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']

for topping in requested_toppings:
    if topping == "green peppers":
        print(f"Sorry, we are out of green peppers right now.")
    else:
        print(f'Adding {topping}.')

#if 'mushrooms' in requested_toppings:
#    print("\nAdding mushrooms.")
#if 'pepperoni' in requested_toppings:
#    print("Adding pepperoni.")
#if 'extra cheese' in requested_toppings:
#    print("Adding extra cheese.")

print("\nFinished making your pizza!")

# Example 2

requested_toppings = [] # Empty list

if requested_toppings: 
    for topping in requested_toppings: # This sees that there is nothing in requested_toppings. so it skips it and goes to the else statement.
        print(f'Adding {topping}.')
    print('\nFinished making your pizza.')
else: 
    print("\nAre you sure you want a plain pizza?")

# This time we start out with an empty list of requested toppings. 
# Instead of jumping right into a for loop, we do a quick check first. 
# When the name of a list is used in an if statement, Python returns True if the list contains at least one item; an empty list evaluates to False. 
# If requested_toppings passes the conditional test, we run the same for loop we used in the previous example. 
# If the conditional test fails, we print a message asking the customer if they really want a plain pizza with no toppings.

# Example 3

available_toppings = ['mushrooms', 'green peppers', 'extra cheese', 'olives', 'pepperoni', 'pineapple']

requested_toppings = ['mushrooms', 'green peppers', 'extra cheese', 'french fries', 'artichokes']

for topping in requested_toppings: # Remember topping holds the current item on each pass.
    if topping in available_toppings:
        print(f'\nAdding {topping}!')
    elif topping == "french fries": 
        print(f"\nSorry we don't sell french fries here.")
    else:
        print(f"\nSorry we don't have {topping}.")

print(f'\nFinished making your pizza!')