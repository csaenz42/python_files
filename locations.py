vacation_destinations = ["Rome", "Venice", "Boston", "Cookville", "Montana"]

print(vacation_destinations)
print(sorted(vacation_destinations)) # This displays the original list sorted alphabetically by using the sorted() function.

print(vacation_destinations)

print(sorted(vacation_destinations, reverse=True)) # This displays the output of the list in reverse order that it was written.

print(vacation_destinations)

vacation_destinations.reverse() # This is setting the variable to reverse in the order that the original list was written.
print(vacation_destinations) # This displays that variable has been permanently changed.
vacation_destinations.reverse() 
print(vacation_destinations) # This would be how you revert the list back to the original order. 

vacation_destinations.sort() # This sets the list to be sorted alphabetically. This is a permamnent change.
print(vacation_destinations)
vacation_destinations.sort(reverse=True)    
print(vacation_destinations)