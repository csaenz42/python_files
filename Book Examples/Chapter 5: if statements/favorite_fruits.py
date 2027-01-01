# 5-7. Favorite Fruit: Make a list of your favorite fruits, and then write a series of independent if statements that check for certain fruits in your list.

# Make a list of your three favorite fruits and call it favorite_fruits.
# Write five if statements. Each should check whether a certain kind of fruit is in your list. If the fruit is in your list, the if block should print a statement, such as You really like bananas!


favorite_fruits = ['apple', 'banana', 'pear', 'mango', 'cherries'] # I need to be able to check each item in this list.  The only way I know how to do that is a for loop.

for fruit in favorite_fruits: # My issue with using a for loop is that the directions call for using an independent if statement.  Is there a way to check each item in a list using an if statement only?
    if fruit == 'banana':
        print("You really like bananas!")

if 'banana' in favorite_fruits: # Using an if statement for a specific item checks the list for that item.
    print('You really like bananas!')

if 'apple' in favorite_fruits:
    print("You really like apples!")

if 'pear' in favorite_fruits:
    print('You really like pears!')

if 'cherries' in favorite_fruits:
    print('You really like cherries!')