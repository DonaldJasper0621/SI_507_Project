import unittest
from hand import Hand
from cards import Deck, Card


class TestHand(unittest.TestCase):
    def test_init(self):
        """Test that a Hand is initialized properly."""
        c1 = Card(suit=0, rank=2)
        c2 = Card(suit=1, rank=5)
        h = Hand([c1, c2])
        self.assertEqual(len(h.cards), 2)
        self.assertIn(c1, h.cards)
        self.assertIn(c2, h.cards)

    def testAddAndRemove(self):
        """
        Test add_card and remove_card.
        - add_card silently fails if the card is already in the hand
        - remove_card returns the removed card or None if not present
        """
        c1 = Card(suit=2, rank=2)
        c2 = Card(suit=2, rank=3)
        h = Hand([c1])
        # add c2 => now we have 2 cards
        h.add_card(c2)
        self.assertIn(c2, h.cards)
        self.assertEqual(len(h.cards), 2)
        # add c1 again => silent fail
        h.add_card(c1)
        self.assertEqual(len(h.cards), 2)
        # remove c2
        removed = h.remove_card(c2)
        self.assertEqual(removed, c2)
        self.assertNotIn(c2, h.cards)
        # remove c2 again => None
        self.assertIsNone(h.remove_card(c2))

    def test_draw(self):
        """Test that draw(deck) draws a card from deck and adds it to the hand."""
        d = Deck()
        h = Hand([])
        old_deck_len = len(d.cards)
        h.draw(d)
        self.assertEqual(len(h.cards), 1)
        self.assertEqual(len(d.cards), old_deck_len - 1)
        self.assertIsInstance(h.cards[0], Card)

    def test_remove_pairs(self):
        """
        Extra Credit 2: remove_pairs should remove pairs of the same rank.
        Even count => remove them all. Odd count => remove all but one.
        """
        c1 = Card(suit=0, rank=10)
        c2 = Card(suit=1, rank=10)
        c3 = Card(suit=2, rank=10)
        c4 = Card(suit=0, rank=5)
        c5 = Card(suit=1, rank=5)
        h = Hand([c1, c2, c3, c4, c5])
        # ranks: 10 => 3 times, 5 => 2 times
        h.remove_pairs()
        # For rank=10, remove 2, keep 1
        # For rank=5, remove both
        self.assertEqual(len(h.cards), 1)
        self.assertEqual(h.cards[0].rank, 10)


if __name__ == "__main__":
    unittest.main()
