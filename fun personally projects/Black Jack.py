'''
BLACK JACK GAME
Rules:
-Jack, Queen and King worth 10, while Ace worth either 1 or 11 (DONE)
-Player must complete their hand before dealer plays  (DONE)
-Dealer must keep hitting until at least 17 pts. (DONE)
-If player hit BlackJack but dealer not, player wins triple the bet. (DONE)
-If player passes 21 (busts) then he loses and game over without dealer having even played.  (DONE)
-If dealer passes 21 (busts) but player not, player wins  (DONE)
-If equal pts, nobody wins  (DONE)
-If none of the above happens, whoever closer to 21 wins  (DONE)
-Deck of cards keep reducing every round, but after 4 rounds must be reset back to normal  (DONE)

advanced features: muiltiple players, double down bet, splits.
'''

import random

#                **********************
#                *       CLASS        *
#                **********************


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = values[rank]

    def __str__(self):
        return "   < " + self.rank + " of " + self.suit + " >"


class Deck:
    def reset(self):  # this will be called as soon as game start so this can replace __init__
        self.full_deck = []  # list of card-objects
        # Create the deck
        for suit in suits:
            for rank in ranks:
                a_card = Card(suit, rank)
                self.full_deck.append(a_card)

        self.card_num = len(self.full_deck)

    def shuffle(self):
        random.shuffle(self.full_deck)

    def deal_one(self):
        self.card_num -= 1
        return self.full_deck.pop(0)


class Player:
    def __init__(self, name):
        self.hand = []
        self.value = 0
        self.name = name
        self.aces = 0

    def status(self):  # shows whats in the hand and the total value
        print(f"With the total VALUE of {self.value}, {self.name}'s cards are:")
        for x in self.hand:
            print(x)
        print("")

    def take_card(self, card):
        self.hand.append(card)
        self.value += card.value
        if card.rank == "Ace":
            self.aces += 1

    def reset_hand(self):
        self.hand = []
        self.value = 0
        self.aces = 0

    # Adjust the values of hand according to number of Aces. Return True if Black Jack
    def ace_adjust(self):
        if self.value == 21 and len(self.hand) == 2:
            return True
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1


#                **********************
#                *  GLOBAL VARIABLE   *
#                **********************

dealer = Player("Dealer")
deck = Deck()

values = {"Two":2, "Three":3, "Four":4, "Five":5, "Six":6, "Seven":7,
         "Eight":8, "Nine":9, "Ten":10, "Jack":10, "Queen":10, "King":10, "Ace":11}
ranks = ["Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King", "Ace"]
suits = ["Hearts", "Clubs", "Spades", "Diamonds"]

round_counter = 0  # Every round there are discarded cards, after 4 rounds, the deck will be reset back to full.
lost_count = 0
win_count = 0


#                **********************
#                *     FUNCTIONS      *
#                **********************

# create player, dealer and deck objects
def set_up_game():
    print("\n\n               Welcome to Black Jack!\n")
    deck.reset()
    deck.shuffle()


def start_new_round():
    global round_counter
    print("\n******************** NEW ROUND ********************\n")
    player1.reset_hand()
    dealer.reset_hand()
    if round_counter == 4:
        deck.reset()
        deck.shuffle()
        round_counter = 0
    print(f"There is currently {deck.card_num} cards in the deck\n")
    player1.take_card(deck.deal_one())
    player1.take_card(deck.deal_one())
    dealer.take_card(deck.deal_one())
    player1.status()
    dealer.status()
    round_counter += 1


def hit_stay_input():
    print("1. Hit      2. Stay")
    while True:
        re_inp = input("Would you like to Hit or to Stay? (1/2): ")
        if re_inp.isnumeric() and (int(re_inp) == 1 or int(re_inp) == 2):
            return int(re_inp)
        else:
            print("Invalid input! Please choose either 1 or 2.")


def startgame_input():
    while True:  # Ask for name
        re_name = input("\nHello, what's your name? ")
        if not re_name.isnumeric():
            break
        else:
            print("Please insert a valid name.")

    while True:  # Ask for budget
        re_budget = input(f"\nNice to meet you, {re_name}. How much cash do you have with you? ")
        if re_budget.isnumeric() and int(re_budget) > 0:
            print(f"{re_budget} has been added to your budget")
            break
        else:
            print("Please insert a valid number")
    return re_name, int(re_budget)


def bet_input(budget):
    while True:
        re_inp = input("How much would you like to bet? ")
        if re_inp.isnumeric() and int(re_inp) > 0:
            if int(re_inp) > budget:
                print("Sorry, you dont have enough money. Please bet a valid number")
                continue
            else:
                print(f"A bet of {re_inp} is placed\n")
                break
        else:
            print("Please insert a valid number")
    return int(re_inp)


def hit_a_card(person):  # player/dealer draw a card
    person.take_card(deck.deal_one())
    person.ace_adjust()
    person.status()


def play_again():
    #  check if player still got dat budget
    if budget == 0:
        print("\nLOL you r broke af get outta here\n")
        return False

    while True:
        re_inp = input("\n(1) Play again          (2) Exit\n"
                       "Would you like to play again?: ")
        if re_inp.isnumeric() and int(re_inp) == 1:
            return True
        elif re_inp.isnumeric() and int(re_inp) == 2:
            return False
        else:
            print("Invalid input!")


def player_turn():  # return True if player can continue, False if player busted.
    print("----------PLAYER TURN----------\n")
    player1.ace_adjust()
    while True:  # Let the player keeps hitting card as much as he want
        user_inp = hit_stay_input()
        if user_inp == 1:  # player wants to hit a card
            print("")
            hit_a_card(player1)
            if player1.value > 21:  # If player busted
                return False
        else:  # player stays so his turn ends
            print(f"Player ends his turn with [{player1.value}] PTS.\n")
            return True


def dealer_turn():
    print("----------DEALER TURN----------\n")
    while dealer.value < 17 or (dealer.value == 17 and dealer.aces > 0):  # Dealer must keep hitting until => 17 pts
        if dealer.value == 17:
            print("Dealer has 17 pts but also have Ace. Dealer will hit a card")
        else:
            print(f"Dealer has only {dealer.value} pts. Dealer will hit a card")
        hit_a_card(dealer)


def winner_checker():
    global budget, win_count, lost_count, bet
    print(f"Player has [{player1.value}] pts and dealer has [{dealer.value}] pts.")

    if player1.ace_adjust():  # If player has blackjack then get bonus 3 times the bet
        print("* Player has a Black Jack! Bonus has been added.*\n")
        bet = bet * 3

    if dealer.value > 21 or dealer.value < player1.value:  # Player WON
        if dealer.value > 21:
            print("Dealer Busted! PLayer WON!!")
        else:
            print("Player has better cards. Player WON!")
        print(f"Congrats, {bet} has been added to your budget")
        budget += bet
        win_count += 1

    elif dealer.value > player1.value:  # Dealer Won
        print("Dealer has better cards. Dealer WON!")
        print(f"You lost your bet of {bet}!")
        budget -= bet
        lost_count += 1

    else:  # DRAW
        print("It's a draw! NOBODY WON!")


#                **********************
#                *        LOGIC       *
#                **********************


if __name__ == "__main__":
    set_up_game()
    name, budget = startgame_input()
    player1 = Player(name)
    start_budget = budget

    while True:  # Repeating making new rounds
        print(f"\nYour current budget is {budget}")
        bet = bet_input(budget)  # Player placing bets:
        start_new_round()

        #  Player's Turn
        if not player_turn():  # If player got busted
            print(f"BUSTED! Player lost!\nYou lost your bet of {bet}!")
            budget -= bet
            lost_count += 1
            if play_again():
                continue
            else:
                break

        #  Dealer's Turn. Python can only reach here if Player has not busted yet
        dealer_turn()

        # Both turns ended, now check for winner:
        winner_checker()

        # Round ends, ask if player wants to keep playing
        if play_again():
            continue
        else:
            break

    print(f"\nGame Finished!\n"
          f"In total, you've won {win_count} hands and lost {lost_count} hands.\n"
          f"You came in with {start_budget} and now leaving with {budget}.\n"
          f"Thanks for playing!")
