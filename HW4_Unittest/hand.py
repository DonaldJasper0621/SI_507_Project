from cards import Deck, Card


class Hand:
    """
    A hand for playing cards.
    """

    def __init__(self, init_cards):
        """
        Initialize the Hand instance.

        Parameters
        ----------
        init_cards: list of Card
            The initial set of Card objects for the hand.
        """
        self.cards = init_cards

    def add_card(self, card):
        """
        Add a card to the hand.
        Silently fails if the card is already in the hand.
        """
        for c in self.cards:
            # same rank and suit means "same card"
            if c.suit == card.suit and c.rank == card.rank:
                return
        self.cards.append(card)

    def remove_card(self, card):
        """
        Remove a card from the hand, if present.

        Returns the removed card, or None if the card was not in the hand.
        """
        for i, c in enumerate(self.cards):
            if c.suit == card.suit and c.rank == card.rank:
                return self.cards.pop(i)
        return None

    def draw(self, deck):
        """
        Draw a card from the deck and add it to the hand.
        (Side effect: the deck loses one card.)
        """
        drawn = deck.deal_card()
        self.add_card(drawn)

    def remove_pairs(self):
        """
        Extra Credit 2:
        Remove all pairs. If there are an even number of a rank, remove them all.
        If odd, remove all but one. E.g., with three-of-a-kind, remove 2 and keep 1.
        """
        rank_count = {}
        for c in self.cards:
            rank_count[c.rank] = rank_count.get(c.rank, 0) + 1

        # Each rank has rank_count[rank] occurrences
        # Keep exactly rank_count[rank] % 2 of them
        to_keep = {rank: (count % 2) for rank, count in rank_count.items()}

        new_cards = []
        used_count = {rank: 0 for rank in rank_count}
        for c in self.cards:
            if used_count[c.rank] < to_keep[c.rank]:
                new_cards.append(c)
                used_count[c.rank] += 1

        self.cards = new_cards
