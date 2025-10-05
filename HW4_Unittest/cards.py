import random

VERSION = 0.01


class Card:
    """
    A standard playing card.

    Class Attributes
    ----------------
    suit_names: list
        the four suit names in order
        0:Diamonds, 1:Clubs, 2:Hearts, 3:Spades

    faces: dict
        maps face cards' rank name
        1:Ace, 11:Jack, 12:Queen, 13:King

    Instance Attributes
    -------------------
    suit: int
        numerical index into suit_names
    suit_name: str
        name of the card's suit
    rank: int
        numerical rank of the card
    rank_name: str
        name of the card's rank (e.g., "King" or "3")
    """

    suit_names = ["Diamonds", "Clubs", "Hearts", "Spades"]
    faces = {1: "Ace", 11: "Jack", 12: "Queen", 13: "King"}

    def __init__(self, suit=0, rank=2):
        self.suit = suit
        self.suit_name = Card.suit_names[self.suit]

        self.rank = rank
        if self.rank in Card.faces:
            self.rank_name = Card.faces[self.rank]
        else:
            self.rank_name = str(self.rank)

    def __str__(self):
        return f"{self.rank_name} of {self.suit_name}"


class Deck:
    """
    A deck of Cards.

    Instance Attributes
    -------------------
    cards: list
        the list of Cards currently in the Deck.
        Initialized to contain all 52 cards in a standard deck
    """

    def __init__(self):
        self.cards = []
        for suit in range(4):
            for rank in range(1, 14):
                c = Card(suit, rank)
                self.cards.append(c)

    def deal_card(self, i=-1):
        """
        Remove a card from the Deck

        Parameters
        ----------
        i: int (optional)
            index of the card to remove; -1 means the "top" of the deck

        Returns
        -------
        Card
            the Card that was removed
        """
        return self.cards.pop(i)

    def shuffle(self):
        """
        Shuffle (randomize the order of) the Cards in self.cards
        """
        random.shuffle(self.cards)

    def replace_card(self, card):
        """
        Put the card back into the deck if it's not already in the deck
        """
        card_strings = [str(c) for c in self.cards]
        if str(card) not in card_strings:
            self.cards.append(card)

    def sort_cards(self):
        """
        Return the Deck to its original order (sorted by suit and rank).
        """
        self.cards = []
        for suit in range(4):
            for rank in range(1, 14):
                c = Card(suit, rank)
                self.cards.append(c)

    def deal_hand(self, hand_size):
        """
        Removes and returns `hand_size` cards from the "top" of the deck.

        Parameters
        ----------
        hand_size: int
            number of cards to deal

        Returns
        -------
        list of Card
            the top hand_size cards
        """
        hand_cards = []
        for _ in range(hand_size):
            hand_cards.append(self.deal_card())
        return hand_cards


def print_hand(hand):
    """
    Utility function to print a list of Cards in a compact form.
    """
    hand_str = "/ "
    for c in hand:
        s = c.suit_name[0]
        r = c.rank_name[0]
        hand_str += r + "of" + s + " / "
    print(hand_str)
