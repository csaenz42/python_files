pizzas = ['pepperoni', 'meat lovers', 'supreme']

for pizza in pizzas:
    print(f'I like {pizza} pizza.')

print(f'I really like pizza.  It is practically a food group.')

friend_pizzas = pizzas[:]
friend_pizzas.append('hawaiian')

pizzas.append('margherita')

print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)