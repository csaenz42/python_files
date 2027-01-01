# Example 1
# This example allows you to see two different outcomes depending on what list you are commenting out to start. 
# The overall goal is to get an outcome based on comparing to a filled list vs an unfilled list. 

#usernames = ['csaenz42', 'linux231', 'saenzc85', 'csaenz8043', 'chris-saenz', 'admin']
usernames = []


if usernames: # Used to check if a list is an empty lists.  Put it another way, using an if statement prior to the for loop allows for the list to be checked to see if there is anything in the list.
    for name in usernames:
        if name == 'admin':
            print(f'Hello {name}, would you like to see a status report?')
        else:
            print(f'Hello {name}, thank you for logging in again.\n')
else: # You want this else statement here so that if and when usernames evaluates to False, because there is nothing in it, then it would print the final statement.
    print(f'\nWe need to find some users!\n')

# Example 2
# Here we are given two lists to examine. current_users is your original list of registered users, and you're updating it as new usernames are accepted. The new_users list is our new or attempted input from new users.
current_users = ['csaenz42', 'linux231', 'saenzc85', 'csaenz8043', 'chris-saenz', 'Admin'] # This list stores actual names of users as they are entered.

new_users = ['windows-admin', 'google-admin', 'practice-range', 'Chris-saenz', 'admin', 'WINDOWS-ADMIN'] # This list is new attempted input.

checking_users = [] #stores lowercase versions of current_users so comparisons from new users are case insensitive.

# We want to start by making a new list, checking users, all lowercase so that we do not change the current users at all and can still make our comparisons.
for name in current_users:
    checking_users.append(name.lower()) # Here we are taking all of the usernames in current_users and making a copy of them in lowercase to checking_users.
print(checking_users) # Here we confirm that the copy was made correctly.

# Now we move on to the actual comparison of the new user entries to the existing current users that were placed in checking users as lowercase copies. 
for name in new_users: # Here we are looking at each name in new users in turn.
    if name.lower() in checking_users: # Now we are making sure that each name in new users is temporarily in turn held as lowercase and checking for an exact match 
                                       # (the word 'in' checks against something for an exact match/ it also is a membership operator and checks whether an item exists inside a collection) in checking users.
        print(f'\nSorry, {name} has already been taken please select another.')
    else: #name not in current_users: # This is where we identify which names are not already listed in current users. 
        current_users.append(name)# Here we add the name as it has been entered in new users so that current users has an updated list. 
        checking_users.append(name.lower())# here we add the name in its lower case version for comparison of future entries.
        print(f'\nThis {name} is available.')
print(current_users) # This is just here to see if it appended the new names to current users
print(checking_users)

# this way both sides are checked against lowercase.