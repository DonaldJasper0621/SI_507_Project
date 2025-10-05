import unittest
import cards
from typing import Type


class TestCard(unittest.TestCase):
    def test_construct_Card(self) -> None:
        c1 = cards.Card(0, 2)
        c2 = cards.Card(1, 1)

        self.assertEqual(c1.suit, 0)
        self.assertEqual(c1.suit_name, "Diamonds")
        self.assertEqual(c1.rank, 2)
        self.assertEqual(c1.rank_name, "2")

        self.assertIsInstance(c1.suit, int)
        self.assertIsInstance(c1.suit_name, str)
        self.assertIsInstance(c1.rank, int)
        self.assertIsInstance(c1.rank_name, str)

        self.assertEqual(c2.suit, 1)
        self.assertEqual(c2.suit_name, "Clubs")
        self.assertEqual(c2.rank, 1)
        self.assertEqual(c2.rank_name, "Ace")

    def test_q1(self) -> tuple[str, str]:
        '''1. rank=12 => rank_name=="Queen"'''
        c = cards.Card(suit=0, rank=12)
        self.assertEqual(c.rank_name, "Queen")
        return ("Queen", c.rank_name)

    def test_q2(self) -> tuple[str, str]:
        '''2. suit=1 => suit_name=="Clubs"'''
        c = cards.Card(suit=1, rank=5)
        self.assertEqual(c.suit_name, "Clubs")
        return ("Clubs", c.suit_name)

    def test_q3(self) -> tuple[str, str]:
        '''3. str(Card(suit=3, rank=13)) => "King of Spades"'''
        c = cards.Card(suit=3, rank=13)
        self.assertEqual(str(c), "King of Spades")
        return ("King of Spades", str(c))

    def test_q4(self) -> tuple[int, int]:
        """4. new Deck => 52 cards"""
        d = cards.Deck()
        self.assertEqual(len(d.cards), 52)
        return (52, len(d.cards))

    def test_q5(self) -> tuple[cards.Card, type]:
        d = cards.Deck()
        c = d.deal_card()
        self.assertIsInstance(c, cards.Card)
        # Now return the *instance* 'c' as Q5[0]
        return (c, type(c))

    def test_q6(self) -> tuple[int, int]:
        """6. deal_card => deck length - 1"""
        d = cards.Deck()
        old_len = len(d.cards)
        d.deal_card()
        new_len = len(d.cards)
        self.assertEqual(new_len, old_len - 1)
        return (old_len - 1, new_len)

    def test_q7(self) -> tuple[int, int]:
        """7. replace_card => deck length + 1 (after dealing one)"""
        d = cards.Deck()
        c = d.deal_card()
        mid_len = len(d.cards)
        d.replace_card(c)
        new_len = len(d.cards)
        self.assertEqual(new_len, mid_len + 1)
        return (mid_len + 1, new_len)

    def test_q8(self) -> tuple[int, int]:
        """8. replace_card with a card already in deck => length unchanged"""
        d = cards.Deck()
        card_in_deck = d.cards[0]
        old_len = len(d.cards)
        d.replace_card(card_in_deck)
        new_len = len(d.cards)
        self.assertEqual(new_len, old_len)
        return (old_len, new_len)


if __name__ == "__main__":
    unittest.main()
