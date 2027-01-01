requested_topping = "mushrooms" # the variable "is set to" the string "mushrooms"

# the following if statement checks if the requested topping is not "anchovies"
if requested_topping != "anchovies":
    print("Hold the anchovies!")

# the following code checks if specific toppings are in the list of requested toppings
# it prints True if the topping is in the list, False otherwise
requested_toppings = ["mushrooms", "green peppers", "anchovies"] # a list of requested toppings
print('pepperoni' in requested_toppings)
print('mushrooms' in requested_toppings)

