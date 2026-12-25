def solution(string):
    listed_String = list(string) # here i created a variable so that I could use the 
    # list function to convert the single string to a list of individual letters. 
    listed_String.reverse() # I then took the variable that I created and used the reverse 
    # method to reverse the order of the list.
    return "".join(listed_String) # Finally i joined the list back together in the newly 
    #reversed order.
    
print(solution("spurs"))