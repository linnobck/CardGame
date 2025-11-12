from cards.card import Card

FOUR_KIND = "4Kind"
FULL_HOUSE = "FullHouse"
FLUSH = "Flush"
THREE_KIND = "3Kind"
TWO_PAIR = "2Pair"
PAIR = "Pair"

HAND_SCORES = {
    FOUR_KIND: 2000,
    FULL_HOUSE: 250,
    FLUSH: 200,
    THREE_KIND: 100,
    TWO_PAIR: 50,
    PAIR: 10,
}


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        ''' adds Card to the hand '''
        self.cards.append(card)

    def reset(self):
        ''' resets hand '''
        self.cards = []

    def discard(self, positions: list):
        ''' discards the cards in the positions given in a list of positions '''
        for p in sorted(positions, reverse=True):
            self.cards.pop(p)


    def check_flush(self, suits) -> bool:
        ''' helper method to check for flush in hand '''
        suits_counts = {}

        # get the different suits with count in hand
        for s in suits:
            suits_counts[s] = suits_counts.get(s, 0) + 1

        # see if there is a suit with 5 or more --> flush
        for i in suits_counts.values():
            if i >= 5:
                return True

        return False
            

    def check_pairs(self, ranks):
        ''' helper method to check if there are any pair, and which ones they are'''
        ranks_count = {}

        # get the different ranks with count in hand
        for r in ranks:
            ranks_count[r] = ranks_count.get(r, 0) + 1

        # for single or double pair
        pair_count = 0

        # to check potential full house
        tripple = False

        # check if tripple or quadrouple pair
        for i in ranks_count.values():
            if i == 4:
                return FOUR_KIND
            elif i == 3:
                tripple = True
            elif i == 2:
                pair_count += 1

        if tripple and pair_count >= 1:
            return FULL_HOUSE

        # check if single or double pair
        # or no pair 
        if pair_count == 2:
            return TWO_PAIR
        elif tripple:
            return THREE_KIND
        elif pair_count == 1:
            return PAIR
        else:
            return None


    def score(self):
        ranks = [card.rank for card in self.cards]
        suits = [card.suit for card in self.cards]

        pair_type = self.check_pairs(ranks)
        is_flush = self.check_flush(suits)

        # check for flush or pairs
        if pair_type == FOUR_KIND:
            return FOUR_KIND
        elif pair_type == FULL_HOUSE:
            return FULL_HOUSE
        elif is_flush:
            return FLUSH
        elif pair_type == THREE_KIND:
            return THREE_KIND
        elif pair_type == TWO_PAIR:
            return TWO_PAIR
        elif pair_type == PAIR:
            return PAIR
        else:
            return None