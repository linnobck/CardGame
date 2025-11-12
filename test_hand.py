from cards.card import Card
from cards.hand import Hand, TWO_PAIR, PAIR, FLUSH, THREE_KIND, FOUR_KIND, FULL_HOUSE

# Card tests
#
# def test_card_color():
#     assert Card(Card.CLUBS, "2").color() == "black"
#     assert Card(Card.SPADES, "2").color() == "black"
#     assert Card(Card.HEARTS, "2").color() == "red"
#     assert Card(Card.DIAMONDS, "K").color() == "red"
#
#
# def test_card_repr():
#     assert repr(Card(Card.CLUBS, "2")) == "2♣"
#     assert repr(Card(Card.SPADES, "10")) == "10♠"
#     assert repr(Card(Card.HEARTS, "K")) == "K♥"
#     assert repr(Card(Card.DIAMONDS, "A")) == "A♦"


def test_hand_add_one():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    assert len(h.cards) == 1
    assert h.cards[0].suit == Card.CLUBS


def test_hand_add_several():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    assert len(h.cards) == 2
    assert h.cards[0].rank == "2"
    assert h.cards[1].rank == "A"


def test_hand_reset():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    assert len(h.cards) == 2
    h.reset()
    assert len(h.cards) == 0


def test_hand_discard_none():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    h.discard([])
    assert len(h.cards) == 2


def test_hand_discard_one_0():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    h.discard([0])
    assert len(h.cards) == 1
    assert h.cards[0].rank == "A"


def test_hand_discard_one_1():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    h.discard([1])
    assert len(h.cards) == 1
    assert h.cards[0].rank == "2"


def test_hand_discard_two():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.CLUBS, "A"))
    h.discard([0, 1])
    assert len(h.cards) == 0


def test_hand_discard_order():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))  # 0
    h.add(Card(Card.CLUBS, "3"))
    h.add(Card(Card.CLUBS, "4"))
    h.add(Card(Card.CLUBS, "5"))  # 3
    h.add(Card(Card.CLUBS, "6"))
    h.add(Card(Card.CLUBS, "7"))  # 5
    h.add(Card(Card.CLUBS, "8"))
    h.discard([0, 3, 5])
    assert len(h.cards) == 4
    assert h.cards[0].rank == "3"
    assert h.cards[1].rank == "4"
    assert h.cards[2].rank == "6"
    assert h.cards[3].rank == "8"


def test_hand_discard_order_different():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))  # 0
    h.add(Card(Card.CLUBS, "3"))  # 1
    h.add(Card(Card.CLUBS, "4"))  # 2
    h.add(Card(Card.CLUBS, "5"))  # 3
    h.add(Card(Card.CLUBS, "6"))  # 4
    h.add(Card(Card.CLUBS, "7"))  # 5
    h.add(Card(Card.CLUBS, "8"))  # 6
    h.discard([0, 6])
    assert len(h.cards) == 5
    assert h.cards[0].rank == "3"
    assert h.cards[1].rank == "4"
    assert h.cards[2].rank == "5"
    assert h.cards[3].rank == "6"
    assert h.cards[4].rank == "7"


def test_hand_score_pair():
    h = Hand()
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.DIAMONDS, "2"))
    assert h.score() == PAIR


def test_hand_score_three_kind():
    h = Hand()
    h.add(Card(Card.HEARTS, "2"))
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.SPADES, "2"))
    assert h.score() == THREE_KIND


def test_hand_score_four_kind():
    h = Hand()
    h.add(Card(Card.HEARTS, "2"))
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.SPADES, "2"))
    h.add(Card(Card.DIAMONDS, "2"))
    assert h.score() == FOUR_KIND


def test_hand_score_two_pair():
    h = Hand()
    h.add(Card(Card.HEARTS, "2"))
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.DIAMONDS, "3"))
    assert h.score() == TWO_PAIR


def test_hand_score_ordering_flush():
    h = Hand()
    h.add(Card(Card.SPADES, "2"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.SPADES, "5"))
    h.add(Card(Card.SPADES, "6"))
    assert h.score() == FLUSH


def test_hand_score_ordering_four_kind_flush():
    h = Hand()
    h.add(Card(Card.HEARTS, "2"))
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.SPADES, "2"))
    h.add(Card(Card.DIAMONDS, "2"))
    h.add(Card(Card.DIAMONDS, "3"))
    h.add(Card(Card.DIAMONDS, "4"))
    h.add(Card(Card.DIAMONDS, "5"))
    h.add(Card(Card.DIAMONDS, "6"))
    assert h.score() == FOUR_KIND


def test_hand_score_ordering_full_house_flush():
    h = Hand()
    h.add(Card(Card.HEARTS, "2"))
    h.add(Card(Card.CLUBS, "2"))
    h.add(Card(Card.SPADES, "2"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.SPADES, "5"))
    h.add(Card(Card.SPADES, "6"))
    assert h.score() == FULL_HOUSE


def test_hand_score_ordering_flush_three_kind():
    h = Hand()
    h.add(Card(Card.HEARTS, "3"))
    h.add(Card(Card.CLUBS, "3"))
    h.add(Card(Card.SPADES, "3"))
    h.add(Card(Card.SPADES, "4"))
    h.add(Card(Card.SPADES, "5"))
    h.add(Card(Card.SPADES, "K"))
    h.add(Card(Card.SPADES, "6"))
    assert h.score() == FLUSH
