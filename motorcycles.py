motorcycles = []

motorcycles.append("honda") # this adds an item to the specified list.
print(motorcycles)

motorcycles.append("suzuki")
print(motorcycles)

motorcycles.append("yamaha")
print(motorcycles)

print(motorcycles[0]) #Prints the specified item in the list.
print(motorcycles[1])
print(motorcycles[2])

motorcycles.insert(0, "ducati")
print(motorcycles)
print(motorcycles[0])

del motorcycles[0] #Deletes the specified list item.
print(motorcycles)

del motorcycles[1] #Deletes suzuki
print(motorcycles)

first_owned = motorcycles.pop(0) #Removes the specified element in the list. 
last_owned = motorcycles.pop() #removes the last element in the list and allows you to reuse the item in this specified variable.
print(f'The last motorcycle I owned was a {last_owned.title()}.')
print(f'The first motorcycle I owned was a {first_owned.title()}.')

motorcycles.append('indian')
motorcycles.append('harley')
motorcycles.append('bmw')
print(motorcycles)

motorcycles.remove('harley')
print(motorcycles)

motorcycles.append('ducati')
motorcycles.insert(0, 'ducati')
print(motorcycles)

# The whole section below is a way of removing information from a list if you don't specifically know where in the list the information is. 
# Using the .remove() method only removes the first occurence of the value you specify.  
# You will have to use a for loop to iterate through the rest of the list and find the rest.
too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f'\nA {too_expensive.title()} is to expensive for me.')