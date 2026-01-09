import random
class player: 
    
    @classmethod
    def remove_name(cls,self):
        cls.change_name(self, " ")
        return "the name has been deleted"
        
    def __init__(self, name):
        self.nameofplayer = name
    
    def change_name(self, newName):
        self.nameofplayer = newName

    def player_number(self):
        print("what's ur number 1 to 10 : ")
        number = int(input("num : "))
        return number

class PC:
    listOfNames = ["Ali", "Mahmoud", "Hassen"]

    def __init__(self):
        self.nameOfpc = random.choice(PC.listOfNames)

    def set_name(self,name):
        self.nameOfpc = name
    
    def pc_number(self):
        return random.randrange(0, 11)
    
class game(player, PC):
    
    def start_or_exist():
        print("start game -s \nexist game -e")
        answer = input("ur choise : ").lower()
        if (f"{answer:.1s}" == "s"):
            return True
        else:
            False
    @staticmethod
    def welcome_message():
        print("welcome, to guessing game ")

    def __init__(self, nameofplayer):
        player.__init__(self, nameofplayer)
        PC.__init__(self)
        

    def whos_turn(self, w):
        if w == "U" or w == "u":
            return True
        else:
            return False 
        
    def show_the_players_input(self, the_choise, the_turn):
        if the_turn:
            print(f"{self.nameofplayer} had choise {the_choise} ")
        else: 
            print(f"the {self.nameOfpc} had choise {the_choise} ")

    def play(self, turn):
        if turn:
            return self.player_number()
        else: 
            return self.pc_number()
    
    def check_matching(self, player_choise: int, Pc_choise: int):
        if player_choise == Pc_choise:
            return True
        else:
            return False
    
    def the_result(self, matching, the_choise1, the_choise2):
        if matching:
            print(f"congratolation, {self.nameofplayer} had win as each of u chois {the_choise1}")    
        else: 
            print("that isn't the right answer")
    
    def hint(self, matching, pc_choise: int):
        if not matching:
            if pc_choise % 2 == 0:
                print("it's an even")
            elif pc_choise % 3 == 0:
                print("it's divided by 3 ")
            elif pc_choise % 4 == 0:
                print("it's divided by 4 ")
            elif pc_choise % 5 == 0:
                print("it's divided by 5 ")
            elif pc_choise % 6 == 0:
                print("it's divided by 6 ")
            else:
                print("it's number of two digit or number of one digite and it's prim number ")
    
            
