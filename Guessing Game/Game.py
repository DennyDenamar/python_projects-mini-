"""

If the player’s guess is higher than the actual number, the program displays “Lower 
number please”. Similarly, if the user’s guess is too low, the program prints “higher 
number please” When the user guesses the correct number, the program displays the 
number of guesses the player used to arrive at the number.

"""

import random

computer_number = random.randint(1,100)


while True:
    
    user_number = int(input("Enter the number: "))
    print(f"You entered: {user_number}") 
    
    if(user_number < computer_number):
        print("Please choose higher value")
    elif(user_number > computer_number):
        print("Please choose lower value ")
    else:
        print(f"Number matched, you choose: {user_number} and computer choose: {computer_number}")        


