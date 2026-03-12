#Rock Paper Scissor game

print("Let´s play a game of Rock, Paper and Scissor")

game = ["Rock", "Paper", "Scissor"]
import random

while True:
    print("*********************************************************")
    index = 1
    for item in game:
        print("(" + str(index) + ") " + item)
        index += 1
    user_input = input("What do you choose?: ")
    random_input = random.randint(1, 3)

    if not user_input.isnumeric() or int(user_input) > 3 or int(user_input) < 1:
        print("*****Invalid input******")
        continue

    print("Computer chose " + str(game[random_input - 1]).upper())
    print("You chose " + str(game[int(user_input) - 1]).upper())

    if(int(user_input) - random_input) == 1 or (int(user_input) - random_input) == -2:
        print("YOU WON!!!")
    elif(int(user_input) - random_input) == -1 or (int(user_input) - random_input) == 2:
        print("YOU LOST!!!")
    else:
        print("ITS A DRAW")
