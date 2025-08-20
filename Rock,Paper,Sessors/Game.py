''' 
RULES FOR THE GAME:
    1> 1 = ROCK, 0 = PAPER, -1 = SCISSORS
    2> COMPUTER WILL RANDOMLY CHOOSE THE ABOVE VALUE
    3> THE OUTPUT WILL COME AFTER THE ANALYSIS OF BOTH THE VALUES BY COMPUTER AND PLAYER

'''

import random

Computer_Value = random.choice([-1,0,1]) # TAKING VALUE FROM COMPUTER BETWEEN (1,0,-1)


print('''
RULES FOR THE GAME:
    1> 1 = rock, 0 = paper, -1 = scissors
    2> COMPUTER WILL RANDOMLY CHOOSE THE ABOVE VALUE
    3> THE OUTPUT WILL COME AFTER THE ANALYSIS OF BOTH THE VALUES BY COMPUTER AND PLAYER
      ''')


Ply_String = input("Enter your play:  ") # TAKING VALUE FROM THE USER BETWEEN (1,0,-1)()
Game_Dict = {"rock":1,"paper":0,"scissors":-1}

if(Ply_String in Game_Dict):

    Ply_Value = Game_Dict[Ply_String] # CONVERTING STRING VALUE OF USER TO INTEGER VALUE TO MAKE AN ANALYSIS AGAINST COMPUTER

    Rev_Dict = {1:"rock",0:"paper",-1:"scissors"}

    print("you choose: ",Ply_String)
    print("computer choose: ",Rev_Dict[Computer_Value])



    if(Computer_Value == Ply_Value):                                       # THIS IS THE MAIN LOGIC OF ANALYSIS OF GAME
        print("IT'S A DRAW!")
    else:
        if(Computer_Value == -1 and Ply_Value == 0):
            print("YOU LOOSE!")
        elif(Computer_Value == -1 and Ply_Value == 1):
            print("YOU WIN!")
        elif(Computer_Value == 0 and Ply_Value == -1):
            print("YOU WIN!")
        elif(Computer_Value == 0 and Ply_Value == 1):
            print("YOU LOOSE!")
        elif(Computer_Value == 1 and Ply_Value == 0):
            print("YOU WIN!")
        elif(Computer_Value == 1 and Ply_Value == -1):
            print("YOU LOOSE!")
        else:
            print("WRONG VALUE!")       
else:
    print('''
          WRONG VALUE ENTERED!
          PLEASE ENTER THE EXACT SAME VALUE GIVEN IN RULES
          ''')            

   