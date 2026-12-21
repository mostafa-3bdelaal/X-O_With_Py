
#X-O Game

import time
import os

class Player:
    def __init__(self):
        self.name = ''
        self.symbol = ''
        
    def enter_player_name(self):
        while True:
            name = input("Enter your name (letters only):  ")
            if name.isalpha():
                self.name = name
                break 
            print("\nInvalid name. Please use letters only.")
            
    def choose_player_symbol(self):
        while True:
            symbol = input(f'\n{self.name}, choose a symbol (X or O):  ').upper()
            if symbol in ['X', 'O']:
                self.symbol = symbol
                break
            print('\nPlease choose X or O.')

class Menu:
    def display_at_start(self):
        print('\n\n\n\t\t\t\t\t\tWelcome to the X-O!\n')
        time.sleep(4)
        os.system("cls" if os.name == "nt" else "clear")  # Clear the screen
        print('1. Start Game.\n2. Quit Game.') 
        choose = input("Enter your choice: ")
        return choose

    def display_at_end(self):
        print('1. Restart Game.\n2. Quit Game.')
        choose = input("Enter your choice: ")
        return choose
    

class Board:
    def __init__(self):
        self.board = [str(i) for i in range(1, 10)]
        
    def display_board(self):
        for i in range(0, 9, 3):
            print("|".join(self.board[i:i + 3]))
            if i < 6:
                print("-" * 5)
                
    def is_cell_empty(self, choice):
        return self.board[choice - 1].isdigit()
    
    def update_board(self, choice, symbol):
        if self.is_cell_empty(choice):
            self.board[choice - 1] = symbol
            return True
        else:
            print("This cell is already taken.")
            return False
        
    def reset_board(self):
        self.board = [str(i) for i in range(1, 10)]
        

class Game:
    def __init__(self):
        self.menu = Menu()
        self.players = [Player(), Player()]
        self.board = Board()
        self.current_player = 0
    
    def enter_player_details(self):
        for num, player in enumerate(self.players, start=1):
            os.system("cls" if os.name == "nt" else "clear")  # Clear the screen when entering player details
            print(f"\n\nPlayer {num}, enter your details: ")
            player.enter_player_name()
            player.choose_player_symbol()
            os.system("cls" if os.name == "nt" else "clear")  # Clear the screen after entering details
    
    def start_game(self):
        choice = self.menu.display_at_start()
        if choice == "1":
            self.enter_player_details()
            self.play_game()
        else:
            self.quit_game()
            
    def play_game(self):
        while True:
            self.play_turn()  
            if self.check_win():
                self.board.display_board()
                print(f"\n{self.players[self.current_player-1].name} wins!")
                choice = self.menu.display_at_end()
                if choice == "1":
                    self.restart_game()
                else:
                    self.quit_game()
                    break
            elif self.check_draw():
                self.board.display_board()
                print("\nIt's a draw!")
                choice = self.menu.display_at_end()
                if choice == "1":
                    self.restart_game()
                else:
                    self.quit_game()
                    break
            
    def play_turn(self):
        player = self.players[self.current_player]
        os.system("cls" if os.name == "nt" else "clear")  # Clear the screen at the start of each player's turn
        self.board.display_board()
        while True:
            try:
                cell_choice = int(input("\nChoose a cell (1-9): "))
                if 1 <= cell_choice <= 9 and self.board.update_board(cell_choice, player.symbol):
                    break
                else:
                    print("\nInvalid input, choose a number between 1 and 9.")
            except ValueError:
                print("\nPlease enter a number between 1 and 9.")
        self.switch_player()
        
    def switch_player(self):
        self.current_player = 1 - self.current_player

    def quit_game(self):
        print("Thank you for playing!")
        
    def check_win(self):
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for pattern in win_patterns:
            if self.board.board[pattern[0]] == self.board.board[pattern[1]] == self.board.board[pattern[2]]:
                return True
        return False

    def restart_game(self):
        self.board.reset_board()
        self.current_player = 0
        self.play_game()

    def check_draw(self):
        return all(not cell.isdigit() for cell in self.board.board)
        

# Start the game
game_instance = Game()
game_instance.start_game()
