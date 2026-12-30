def count_sheeps(sheep):
  count = 0  # This is creating a variable called count and assigning the value 0 to it.

  for s in sheep: # The for loop will go through the list one item at a time. sheep is the input that is given. s holds the current item on each pass. sheep is the whole list that we are going through.
    if s == True: # Asks is s equal to True? 
      count = count + 1 # Adds 1 to count and saves the result back to count. Python works on the right side of = first then saves the value to the left side.
  return count

print(count_sheeps([True, False, True]))