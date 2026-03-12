'''
This is not really a game because it is all automated between 2 computers.
The game is: each player has half a deck of cards. Every turn each player will draw one card,
and the one with higher value will take both of those cards into his deck. When theres a draw,
both players set aside 3 cards from their decks and the card they just drew. If next round its a draw
again then they have to put aside cards again, until theres a round that someone won, and that person
will win all those cards that were put aside. Whoever ran out of cards first loses.
'''

import random

#Global Varriable
value = {"Two":2, "Three":3, "Four":4, "Five":5, "Six":6, "Seven":7,
         "Eight":8, "Nine":9, "Ten":10, "Jack":11, "Queen":12, "King":13, "Ace":14}
rank = ["Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King", "Ace"]
suit = ["Hearts", "Clubs", "Spades", "Diamonds"]

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = value[rank]

    def __str__(self):
        return self.rank + " of " + self.suit


class Deck:
    def __init__(self):
        self.card_list = []
        for a_suit in suit:
            for a_rank in rank:
                a_card = Card(a_suit, a_rank)
                self.card_list.append(a_card)

    def shuffle(self):
        random.shuffle(self.card_list)

    def deal_one(self):
        return self.card_list.pop()


###########
    def split_half(self):
        half = []
        for x in range(int(len(self.card_list)/2)):
            half.append(self.card_list.pop())
        return half, self.card_list


class Player:
    def __init__(self, cards):
        self.card_list = cards

    def deal_one(self):
        return self.card_list.pop(0)

    def take_cards(self, cards):
        for card in cards:
            self.card_list.append(card)


#create deck
new_deck = Deck()
new_deck.shuffle()

#split deck in half and give to each player
half1, half2 = new_deck.split_half()
player1 = Player(half1)
player2 = Player(half2)

card_holder = []
while True:
    #each player take a card
    p1_card = player1.deal_one()
    p2_card = player2.deal_one()
    print("Player 1 card is " + str(p1_card))
    print("Player 2 card is " + str(p2_card))

    card_holder.append(p1_card)
    card_holder.append(p2_card)

    if p1_card.value < p2_card.value:
        player2.take_cards(card_holder)
        print("Player 2 won and takes " + str(len(card_holder)) + " cards")
        card_holder = []
    elif p1_card.value > p2_card.value:
        player1.take_cards(card_holder)
        print("Player 1 won and takes " + str(len(card_holder)) + " cards")
        card_holder = []
    elif p1_card.value == p2_card.value:
        print("DRAW! Both players put cards in holder")
        if len(player1.card_list) < 3 or len(player2.card_list) < 3:
            break
        for _ in range(3):
            card1 = player1.deal_one()
            card2 = player2.deal_one()
            card_holder.append(card1)
            card_holder.append(card2)
    print("End of round, player 1 has " + str(len(player1.card_list))
          + ", Player 2 has "  + str(len(player2.card_list)) +
          ", and placeholder has " + str(len(card_holder)))
    print("*************************************")
    if len(player1.card_list) == 0 or len(player2.card_list) == 0:
        break

print("Game finished!")












