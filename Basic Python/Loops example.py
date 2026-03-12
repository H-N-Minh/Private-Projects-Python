#Game: guess a random number between 1 - 100
import random
min_value = 0
max_value = 100
max_guesses = 10
computer_guess = random.randint(min_value, max_value)

print("Guess an integer between " + str(min_value) + " and " + str(max_value))
print("you have " + str(max_guesses) + " guesses.")

for counter in range(1, max_guesses + 1):
    guess = input("Please place your " + str(counter) + ". guess: ")

    if not guess.isnumeric():
        print("Invalid input")
        continue
        
    if int(guess) == computer_guess:
        print("Congratulations, you guessed the correct number")
        break
    elif int(guess) > computer_guess:
        print("Guess lower")
    else:
        print("Guess higher")

if counter == max_guesses:
    print("You are out of guesses. The correct number was " + str(computer_guess) +".")
print("Have a good day!!")