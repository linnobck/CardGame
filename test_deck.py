from cards.deck import Deck


def test_deck_len():
    d = Deck()
    assert len(d) == 52
    d.deal()
    assert len(d) == 51
    d.deal()
    assert len(d) == 50

    d2 = Deck()
    assert len(d2) == 52
    d2.deal()
    assert len(d2) == 51


def test_deck_is_shuffled():
    d = Deck()
    cards_one = [str(d.deal()) for _ in range(5)]

    d2 = Deck()
    cards_two = [str(d2.deal()) for _ in range(5)]

    # shouldn't have drawn the same cards, indicates lack of shuffling
    assert cards_one != cards_two


def test_deck_len_resets():
    d = Deck()
    assert len(d) == 52
    d.deal()
    d.deal()
    assert len(d) == 50
    d.shuffle()
    assert len(d) == 52


def test_deck_reshuffle():
    d = Deck()
    first = d.deal()
    d.shuffle()
    # ensure the card wasn't placed back on top
    assert d.deal() != first
    while len(d) > 1:
        d.deal()
    last = d.deal()
    # in fact, it was placed on bottom
    assert str(first) == str(last)
