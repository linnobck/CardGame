from rich.prompt import Confirm
from cards.deck import Deck
from cards.hand import Hand
from cards.utils import show_game_state, prompt_for_discards


def main():
    """
    Implement this function according to the rules set out in README.md

    Use show_card_table and show_discard_prompt as needed.
    """
    # TODO: initialize game here
    deck = Deck()
    hand = Hand()
    round_scores = []
    game_over = False

    # this game loop will run until we hit the break below
    while True:
        # TODO: round initalization
        # shuffle cards if needed
        if len(deck) < 15:
            deck.shuffle()

        hand.reset()

        # TODO: deal initial hand
        deal_count = 7
        for i in range(deal_count):
            card = deck.deal()
            if card:
                hand.add(card)

        # TODO: Call show_game_state after hand is dealt!
        show_game_state(deck=deck, hand=hand, round_scores=round_scores)
        
        # TODO: process discards (see docstring for `prompt_for_discards` for details)
        discards = prompt_for_discards()
        hand.discard(discards)
        # for each discarded card, draw a new one
        for _ in discards:
            new_card = deck.deal() 
            hand.add(new_card)


        # TODO: show final hand with updated scores list
        # if hand did not score, set game_over to True

        show_game_state(deck=deck, hand=hand, round_scores=round_scores)
        
        final_score = hand.score()
        
        if final_score:
            print(f"Your final score: {final_score}")  
            round_scores.append(final_score)    
        else:
            game_over = True


        # DO NOT MODIFY BELOW THIS LINE -------------------

        # if game_over hasn't been set, will wait for confirmation of next round
        if game_over or not Confirm.ask("Next Round?"):
            break

    print("Did Not Score, Game Over!")


if __name__ == "__main__":
    main()
