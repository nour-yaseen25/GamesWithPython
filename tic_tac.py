import os
import time
def clear_screen():
   os.system("cls" if os.name=="nt" else "clear") 

class Player:
    def __init__(self):
        self.name = ""
        self.symbol = ""

    def choose_name(self):
     while True:
        name=input("Enter your name (letters only): ")
        if name.strip().isalpha():
            self.name=name.strip()
            break
        else:
         print("Invalid name. Please use letters only")
    
    def choose_symbol(self, taken_symbols=None):
     if taken_symbols is None:
        taken_symbols = []
     while True:
        symbol = input(f"{self.name}, choose your symbol (a single letter): ")
        if symbol.isalpha() and len(symbol) == 1 and symbol.upper() not in taken_symbols:
            self.symbol = symbol.upper()
            break
        print("Invalid or already taken symbol. Try again")


class Menu:
    def start_menue():
      text_start="""
Welcome to my X-O game!
1. Start Game
2. Quit Game
"""
      print(text_start)
      while True:
       choice=input("Enter your choice (1 or 2): ")
       if Menu.check_choice(choice):
        return choice
   
    def end_menue():
      text_end="""
Game Over!
1. Restart Game
2. Quit Game
"""
      print(text_end)
      while True:
       choice=input("Enter your choice (1 or 2): ")
       if Menu.check_choice(choice):
        return choice
   
    def check_choice(choice):
       if choice=="1" or choice=="2" :
          return True
       else:
          return False
      

class Board:
   
   def __init__(self):
      self.board=[ ] # list comprehencion [str (i) for i in range(1,10)]
      for i in range(1,10):
         self.board.append(str(i))

   def display(self):
      for i in range(0,9,3):
         print(" | ".join(self.board[i:i+3]))
         if(i<6):
             print("-"*5)

   def update(self,symbol,position):
      if(self.board[position-1].isdigit()):
         self.board[position-1]=symbol
         return True
      else:
         print("The place is chosen, please choose another place!")
         return False
     
   def reset(self):
      self.board=[ str (i) for i in range(1,10)]

class Game:
   def __init__(self):
      self.players =[Player(),Player()]
      self.board= Board()
      self.current_player_index=0
    
   def start_game(self):
       choice=Menu.start_menue()
       if(choice == "1"):
          self.setup()
          self.play()
       else:
          self.quit()
          
   def setup(self):
      taken_symbols = []
      for number, player in enumerate(self.players, start=1):
        print(f"player {number} , enter your details:")
        player.choose_name()
        player.choose_symbol(taken_symbols=taken_symbols)
        taken_symbols.append(player.symbol)

   def play(self):
      while True:
        self.play_turn()
        if(self.win() or self.draw()):
           choice=Menu.end_menue()
           if choice == "1":
              self.restart()
              break
           else:
              self.quit()
              break

   def win(self):
     winning = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
     
     for combo in winning:
      if (self.board.board[combo[0]] ==self.board.board[combo[1]]==self.board.board[combo[2]]):
            symbol=self.board.board[combo[0]]
            self.board.display()
            if symbol==self.players[0].symbol:
             print(f"{self.players[0].name} with {self.players[0].symbol} wins!")
            elif symbol==self.players[1].symbol:
             print(f"{self.players[1].name} with {self.players[1].symbol} wins!")
            return True
     return False

   def draw(self):
    if all(not cell.isdigit() for cell in self.board.board):
        print("Nobody won!")
        return True
    return False
   
   def restart(self):
      self.board.reset() 
      self.current_player_index=0
      self.play()    

   def play_turn(self):
      turn_player= self.players[self.current_player_index]
      print(f"{turn_player.name}'s turn {turn_player.symbol}")
      self.board.display()
      while True:
       try:
         place=int(input("Enter the place of cell(1-9)"))
         if( 9>=place and place>=1 and self.board.update(turn_player.symbol,place)):
          break
       except:
        print("please enter a number between (1-9)")
      self.current_player_index=1-self.current_player_index
      time.sleep(1)
      clear_screen()
         

   def quit(self):
      print("End Game, Thank you for playing!")
   

game=Game()
game.start_game()
