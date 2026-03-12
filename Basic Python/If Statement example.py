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

    if int(user_input) == random_input:
        print("It´s a draw! You both chose " + str(game[random_input - 1]))
        continue

    print("Computer chose " + str(game[random_input - 1]).upper())

    if int(user_input) == 1:
        print("You chose ROCK")
        if random_input == 2:
            print("You lost!, Paper covered Rock.")
        else:
            print("You won! Rock beats Scissor")

    if int(user_input) == 2:
        print("You chose PAPER")
        if random_input == 1:
            print("You won! Paper covered Rock.")
        else:
            print("You lost! Scissor cuts Paper")

    if int(user_input) == 3:
        print("You chose SCISSOR")
        if random_input == 1:
            print("You lost! Rock smashes Scissor")
        else:
            print("You won! Scissor cuts Paper")

