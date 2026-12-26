# this is another example of a tuple.
basic_foods = ("apple", "banana", "carrot", "mango", "jello")
for food in basic_foods:
    print(food)

# Trying to modify a tuple will result in an error:
# basic_foods[0] = "orange"  # This will raise a TypeError

basic_foods = ("\norange", "banana", "pineapple", "mango", "orange")
for food in basic_foods:
    print(food)