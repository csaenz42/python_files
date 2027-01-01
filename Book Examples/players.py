players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("The first three items in the list are:")
print(players[:3])
# for player in players[:3]: #This is called slicing.  
    # We are looking up to index 3 but not including index 3.
#    print(player.title()) # This prints index 0,1,2 as it loops and then 
    # capitalizes the names.

# Other note about slicing.  When something is sliced it makes a new list.  The new list is 
# what the for loop goes through.  

# if you are wanting to keep the temporary list you need to specify a variable for the slice to be saved to. 

print("\nThree items from the middle of the list are:")
print(players[1:4])

print("\nThe last three items in the list are:")
print(players[-3:])