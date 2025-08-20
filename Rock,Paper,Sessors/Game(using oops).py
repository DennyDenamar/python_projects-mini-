''' 
RULES FOR THE GAME:
    1> 1 = ROCK, 0 = PAPER, -1 = SCISSORS
    2> COMPUTER WILL RANDOMLY CHOOSE THE ABOVE VALUE
    3> THE OUTPUT WILL COME AFTER THE ANALYSIS OF BOTH THE VALUES BY COMPUTER AND PLAYER

'''

import random

Ply_Str = input("Enter your play: ")

class play:
    Computer_Value = random.choice([1,0,-1])
    Ply_Dict= {"rock":1,"paper":0,"scissors":-1}
    Rev_Dict = {1:"rock",0:"paper",-1:"scissors"}

    def __init__(self,Ply_Str):
        self.Ply_Str = Ply_Str

    if(Ply_Str in Ply_Dict):

        def game_logic(self):
            self.Ply_Value = self.Ply_Dict[self.Ply_Str]
            print("you choose: ",self.Ply_Str)
            print("computer choose: ",self.Rev_Dict[self.Computer_Value])

            
        def analysis_logic(self):
            
                if(self.Computer_Value == self.Ply_Value):                                       # THIS IS THE MAIN LOGIC OF ANALYSIS OF GAME
                    print("IT'S A DRAW!")
                else:
                    if(self.Computer_Value == -1 and self.Ply_Value == 0):
                        print("YOU LOOSE!")
                    elif(self.Computer_Value == -1 and self.Ply_Value == 1):
                        print("YOU WIN!")
                    elif(self.Computer_Value == 0 and self.Ply_Value == -1):
                        print("YOU WIN!")
                    elif(self.Computer_Value == 0 and self.Ply_Value == 1):
                        print("YOU LOOSE!")
                    elif(self.Computer_Value == 1 and self.Ply_Value == 0):
                        print("YOU WIN!")
                    elif(self.Computer_Value == 1 and self.Ply_Value == -1):
                        print("YOU LOOSE!")
                    else:
                        print("WRONG VALUE!")     
    else:
     print('''
          WRONG VALUE ENTERED!
          PLEASE ENTER THE EXACT SAME VALUE GIVEN IN RULES
          ''')     

one = play(Ply_Str)
one.game_logic()
one.analysis_logic()