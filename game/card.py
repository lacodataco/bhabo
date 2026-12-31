class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank} of {self.suit}"

if __name__ == "__main__":
    a = Card("Hearts", 4)
    print(a.suit)
    print(a.rank)
    print(a)