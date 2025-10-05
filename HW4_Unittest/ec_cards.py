import random


class Card:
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
    def __init__(self):
        self.cards = []
        for suit in range(4):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))

    def deal_card(self, i=0):
        return self.cards.pop(i)

    def shuffle(self):
        random.shuffle(self.cards)

    def replace_card(self, card):
        card_strings = [str(c) for c in self.cards]
        if str(card) not in card_strings:
            self.cards.append(card)

    def sort_cards(self):
        self.cards = []
        for suit in range(4):
            for rank in range(1, 14):
                self.cards.append(Card(suit, rank))

    def deal_hand(self, hand_size):
        hand_cards = []
        for _ in range(hand_size):
            hand_cards.append(self.deal_card())
        return hand_cards

    def deal(self, numHand, numCard):
        """
        Extra Credit 2:
        Distribute cards in round-robin style to `numHand` separate Hand objects.
        If numCard = -1, deal all remaining cards. If there's an insufficient number of cards,
        deal as many as possible in a round-robin manner.

        Returns: list of Hand objects.
        """
        # We’ll also define the Hand class below so it’s all in one file
        hands = []
        for _ in range(numHand):
            hands.append(Hand([]))

        if numCard == -1:
            # deal all cards round-robin
            card_index = 0
            while len(self.cards) > 0:
                hand_index = card_index % numHand
                # deal a card
                hands[hand_index].cards.append(self.deal_card())
                card_index += 1
        else:
            # deal exactly numCard to each hand, or as many as remain if not enough
            total_needed = numHand * numCard
            if total_needed > len(self.cards):
                # we'll deal all the remaining cards, round-robin
                card_index = 0
                while len(self.cards) > 0:
                    hand_index = card_index % numHand
                    hands[hand_index].cards.append(self.deal_card())
                    card_index += 1
            else:
                # we have enough cards to deal exactly numCard to each hand
                card_index = 0
                for i in range(numCard):  # each "round" deals 1 card to each hand
                    for j in range(numHand):
                        hands[j].cards.append(self.deal_card())
                        card_index += 1
        return hands


class Hand:
    """
    Copied from hand.py so we have everything in ec_cards.py
    """

    def __init__(self, init_cards):
        self.cards = init_cards

    def add_card(self, card):
        for c in self.cards:
            if c.suit == card.suit and c.rank == card.rank:
                return
        self.cards.append(card)

    def remove_card(self, card):
        for i, c in enumerate(self.cards):
            if c.suit == card.suit and c.rank == card.rank:
                return self.cards.pop(i)
        return None

    def draw(self, deck):
        drawn = deck.deal_card()
        self.add_card(drawn)

    def remove_pairs(self):
        rank_count = {}
        for c in self.cards:
            rank_count[c.rank] = rank_count.get(c.rank, 0) + 1
        to_keep = {rank: (count % 2) for rank, count in rank_count.items()}
        new_cards = []
        used_count = {rank: 0 for rank in rank_count}
        for c in self.cards:
            if used_count[c.rank] < to_keep[c.rank]:
                new_cards.append(c)
                used_count[c.rank] += 1
        self.cards = new_cards
