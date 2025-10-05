import unittest
from ec_cards import Deck, Hand


class TestECCards(unittest.TestCase):
    def test_deal_even(self):
        """
        Round-robin with enough cards to deal exactly numCard to each hand.
        Suppose we want 4 hands, 5 cards each => total 20 cards
        Each hand ends with 5 cards.
        """
        d = Deck()
        h_list = d.deal(4, 5)  # 4 hands, 5 cards each
        self.assertEqual(len(h_list), 4)
        for hand in h_list:
            self.assertEqual(len(hand.cards), 5)
        # deck had 52 => 32 left
        self.assertEqual(len(d.cards), 52 - 20)

    def test_deal_not_enough(self):
        """
        If total_needed > deck size, we still deal all cards in round-robin, then run out.
        For instance, 10 hands each wanting 6 cards => total_needed=60 which is > 52,
        So we deal all 52 in a round-robin manner.
        """
        d = Deck()
        h_list = d.deal(10, 6)  # total_needed=60 > decksize=52
        self.assertEqual(len(h_list), 10)
        total_dealt = 52  # all cards
        self.assertEqual(len(d.cards), 0)  # deck is empty
        sum_cards = sum(len(h.cards) for h in h_list)
        self.assertEqual(sum_cards, total_dealt)  # 52 total cards distributed

    def test_deal_all_neg1(self):
        """
        If numCard == -1, deal all the cards in round-robin no matter what
        """
        d = Deck()
        h_list = d.deal(5, -1)  # all 52 cards, round-robin among 5 hands
        self.assertEqual(len(h_list), 5)
        self.assertEqual(len(d.cards), 0)
        sum_cards = sum(len(h.cards) for h in h_list)
        self.assertEqual(sum_cards, 52)

    def test_deal_round_robin_order(self):
        """
        Confirm that the dealing is round-robin. By default, the deck is in sorted order
        so the first card is "Ace of Diamonds" (rank=1, suit=0),
        second is "2 of Diamonds" (rank=2, suit=0), etc.
        We'll check the first few cards in each hand to confirm round-robin distribution.
        """
        d = Deck()
        h_list = d.deal(3, 2)
        # each of the 3 hands should get 2 cards
        # distribution order:
        #   - hand0 gets the deck's top card (#1)
        #   - hand1 gets the deck's next card (#2)
        #   - hand2 gets the next (#3)
        #   - back to hand0 (#4)
        #   - hand1 (#5)
        #   - hand2 (#6)
        # So the first 6 cards in the original deck are dealt in that sequence.

        # Original deck in sorted order =>
        # 1) Ace of Diamonds (rank=1,suit=0)
        # 2) 2 of Diamonds (rank=2,suit=0)
        # 3) 3 of Diamonds (rank=3,suit=0)
        # 4) 4 of Diamonds (rank=4,suit=0)
        # 5) 5 of Diamonds (rank=5,suit=0)
        # 6) 6 of Diamonds (rank=6,suit=0)
        # etc

        hand0_cards = h_list[0].cards
        hand1_cards = h_list[1].cards
        hand2_cards = h_list[2].cards

        # hand0 gets card #1 and #4
        self.assertEqual(str(hand0_cards[0]), "Ace of Diamonds")  # first card
        self.assertEqual(str(hand0_cards[1]), "4 of Diamonds")  # fourth card

        # hand1 gets card #2 and #5
        self.assertEqual(str(hand1_cards[0]), "2 of Diamonds")
        self.assertEqual(str(hand1_cards[1]), "5 of Diamonds")

        # hand2 gets card #3 and #6
        self.assertEqual(str(hand2_cards[0]), "3 of Diamonds")
        self.assertEqual(str(hand2_cards[1]), "6 of Diamonds")


if __name__ == "__main__":
    unittest.main()
