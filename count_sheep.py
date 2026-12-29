def count_sheeps(sheep):
  count = 0  # This is creating a variable called count and assigning the value 0 to it.

  for s in sheep: # The for loop will go through the list one item at a time. s holds the current item on each pass. sheep is the whole list that we are going through.
    if s == True: # Asks is s equal to True? 
      count += 1 # Adds 1 to count and saves the result back to count. 
  return count

