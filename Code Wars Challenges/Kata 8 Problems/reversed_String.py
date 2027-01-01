def solution(string):
    seperatedString = list(string) # Created a variable and associated it to the given string.
    # Each character of the original string was split up into individual elements formulating a list by using the list() function.
    seperatedString.reverse() # The newly created list was then reversed  by using the reverse() method.
    return "".join(seperatedString) # Finally, the reversed list was rejoined together into a single string in the reversed order.
    

print(type(solution("Love"))) # This confirms that the output is indeed a string by using the type() function.
print(solution("Love")) # this displays that final output for the function to confirm that it is performing correctly.

def solution(string):
    listed_String = list(string) # here i created a variable so that I could use the 
    # list function to convert the single string to a list of individual letters. 
    listed_String.reverse() # I then took the variable that I created and used the reverse 
    # method to reverse the order of the list.
    return "".join(listed_String) # Finally i joined the list back together in the newly 
    #reversed order.
    
print(solution("spurs"))