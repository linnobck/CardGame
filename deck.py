# To import Card, use absolute imports
from cards.card import Card
import random


class Deck:
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    suits = [Card.HEARTS, Card.DIAMONDS, Card.CLUBS, Card.SPADES]

    def __init__(self):
        '''
        Input: takes no arguments, but should initialize your deck with all 52 cards.
        
        This function initializes the card deck with all cards and shuffles it.
        It also initializes a counter to keep track of many cards have been dealt,
        and a list to track which specific ones.

        Output: -
        '''

        # Initializes deck with all cards and shuffles
        self.cards: list[Card] = [] # track dealt cards
        self.dealt_cards = 0  # count dealt cards
        self.initialize_cards()
        self.shuffle()


    def __len__(self) -> int:
        ''' Returns number of cards left in deck'''
        return len(self.cards) - self.dealt_cards


    def initialize_cards(self):
        ''' Helper function to create full card deck'''
        for suit in self.suits:
            for rank in self.ranks:
                new_card = Card(suit, rank)
                self.cards.append(new_card)


    def deal(self):
        ''' Removes the top card from the deck and returns it '''
        if len(self)== 0:
            return None
        
        # next card is at index of dealt cards
        card_index = self.dealt_cards
        card = self.cards[card_index]
        self.dealt_cards += 1
        
        return card


    def shuffle(self) -> None:
        '''
        Input: Self

        This function shuffles only the cards that have already been dealt,
        and then puts them back to the bottom of the stack of fresh undealt cards.

        Output: None
        '''
        if self.dealt_cards == 0:
            # full deck shuffle
            random.shuffle(self.cards)
            print("Deck reset and fully shuffled!")
            return
        
        dealt_cards = self.cards[:self.dealt_cards] # shuffle
        undealt_cards = self.cards[self.dealt_cards:] # keep normal
        
        # shuffle only dealt cards
        random.shuffle(dealt_cards)
        
        # put cards back together
        self.cards = undealt_cards + dealt_cards
       
        self.dealt_cards = 0 
        print("Cards have been shuffled")



    
