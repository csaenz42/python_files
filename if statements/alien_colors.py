# This file just goes through different versions of if statements using an if elif else chain. 
alien_color = 'green'

if alien_color == 'green':
    print("You have earned 5 points!")

alien_color = 'yellow'

if alien_color == 'green':
    print("You have earned 5 points!")

alien_color = 'red'

if alien_color == 'green':
    print("The color was green. You have earned 5 points!")
elif alien_color == 'yellow':
    print("The color was yellow. You have earned 10 points!")
else:
    print("Congratulations! The color was Red and you have earned 15 points!")

alien_color = 'green'

if alien_color == 'green':
    print("The color was green. You have earned 5 points!")
elif alien_color == 'yellow':
    print("The color was yellow. You have earned 10 points!")
else:
    print("Congratulations! The color was Red and you have earned 15 points!")

alien_color = 'yellow'

if alien_color == 'green':
    print("The color was green. You have earned 5 points!")
elif alien_color == 'yellow':
    print("The color was yellow. You have earned 10 points!")
else:
    print("Congratulations! The color was Red and you have earned 15 points!")
