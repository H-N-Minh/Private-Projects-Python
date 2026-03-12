def print_game(draw_pattern, row_pattern_order):  # print the borders as well as the value in each slot.
    print('\n' * 10)
    for x,y in row_pattern_order.items():
        print_value = ""  # This contains all strings that will be printed to form a row.
        for code in y:
            print_value += draw_pattern[code]
        print(print_value)


def valid_slot_input(turn, valid_input_list):  # Check if user input is digit, in valid range and still available.
    while True:
        user_input = input(f"Player {turn}, please choose a slot: ")
        if user_input.isdigit():
            if int(user_input) in valid_input_list:  # Input is digit and valid and available
                break
            else:
                if int(user_input) in range(1,10):  # Input is digit and valid but not available
                    print(f"Slot {user_input} is already taken. Please choose another slot.")
                else:  # Input is a digit but not valid
                    print("Invalid input, choose a number from 1 to 10")
        else:  # Input is not a digit
            print("Invalid input, choose a number from 1 to 10.")
    # The while loop only break when the input is valid, and when it does, return that input.
    return int(user_input)


#  This function does 3 things:
# - Set "x" or "o" in position user picked
# - Add player's choice to their choice_list (GLOBAL)
# - Remove that choice from valid_input_list so player cant pick that slot again. (GLOBAL)
def apply_input_to_game(turn, user_input):
    global x_choice_list, O_choice_list, valid_input_list
    if turn == "X":
        draw_pattern[user_input] = "X"
        x_choice_list.append(user_input)
    else:
        draw_pattern[user_input] = "O"
        O_choice_list.append(user_input)
    valid_input_list.remove(user_input)


def turn_switcher(turn):  # Whichever input this function receives, it will return the other one
    if turn == "X":
        return "O"
    else:
        return "X"


def win_check(x_choice_list, O_choice_list, win_positions):  # If someone won, this will return True, otherwise False.
    if len(x_choice_list) >= 3:  # At least 3 moves is required to win the game
        for x,y in win_positions.items():
            if set(y).issubset(set(x_choice_list)):  # check if x_list contains any of the winning sequence
                print("Player X has won the game.")
                return True
    if len(O_choice_list) >= 3:
        for x,y in win_positions.items():
            if set(y).issubset(set(O_choice_list)):  # check if y_list contains any of the winning sequence
                print("Player O has won the game.")
                return True
    return False  # if this command line is reached, that means "return True" is never reached, which means no one has won yet


#  VARIABLES
# Print the string when its number is called:
draw_pattern = {1:"₁", 2:"₂", 3:"₃", 4:"₄", 5:"₅", 6:"₆", 7:" ₇", 8:"₈", 9:"₉",
                10:"     |     |     ", 11:"-----------------", 12:"  ", 13:"  |  "}

# Group of strings to be called to print a full row (The game has 11 rows, so 11 groups)
row_pattern_order = {1:[10], 2:[12,1,13,2,13,3,12], 3:[10], 4:[11], # first 3 squares
                     5:[10], 6:[12,4,13,5,13,6,12], 7:[10], 8:[11], # 3 squares mid
                     9:[10], 10:[12,7,13,8,13,9,12], 11:[10]} # bottom 3 squares

# if x/O_choice_list contains 1 of the winning positions then the game ends.
win_positions = {1: [1,4,7], 2:[2,5,8], 3:[3,6,9], 4:[1,2,3], 5:[4,5,60], 6:[7,8,9],
                 7: [1,5,9], 8:[3,5,7]}

# GLOBAL
valid_input_list = list(range(1,10))
x_choice_list = []
O_choice_list = []

# logic:
print_game(draw_pattern, row_pattern_order)
turn = "X"  # Player X will start the game.
while True:
    user_input = valid_slot_input(turn, valid_input_list)  # Ask to pick a slot
    apply_input_to_game(turn, user_input)  # Calculating the changes
    print_game(draw_pattern, row_pattern_order)  # Show user the game with new input
    turn = turn_switcher(turn)
    if win_check(x_choice_list, O_choice_list, win_positions):  # If someone wins then stop game
        break
    elif len(valid_input_list) == 0:  # If no more legal move then its a draw and stop game.
        print("Its a draw")
        break
print("Game finished \nGoodbye")


