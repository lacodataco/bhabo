from card import Card
import random

class Deck:
    def __init__(self):
        suits = ["Hearts", "Diamonds", "Spades", "Clubs"]
        ranks = list(range(1, 14))

        self.cards = [Card(suit, rank) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, num_players):
        # create {num_players} number of hands
        player_hands = [[] for _ in range(num_players)]

        # deal cards evenly into hands
        for index, card in enumerate(self.cards):
            player_hands[index % num_players].append(card)
        return player_hands

# Testing
a = Deck()


# # Deal Test
# a.shuffle()
# count = 1
# player_hands = a.deal(3)
# for hand in player_hands:
#     print(f"Player {count} Hand \n")
#     for card in hand:
#         print(card)
#     count += 1

# # Shuffle Test
# print(a.cards[0])
# a.shuffle()
# print(a.cards[0])

# # Card structure passes to Deck Test
# Card.display(a.cards[0])
# print(a.cards[0].rank)
# print(a.cards[0].suit)