# Card Game

For this assignment, you will be implementing a single player card game.

The game has the following rules:

The game starts with a standard 52 card deck. Each card has a distinct rank and suit.

- Ranks: A, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K
- Suits: Hearts, Diamonds, Clubs, Spades

The game is played in rounds, each round:

- The deck is shuffled.
- The player is dealt and shown a new seven card hand.
- The player may discard up to five cards, and draw replacements.
- The best five card hand out of the remaining seven cards is scored. See 'Scoring Rules' below.
- All cards from the hand are discarded at the end of the round.

If a hand fails to score, the game is over. There is no "win condition", your goal is to get the highest score you can before getting a game over.


### Scoring Rules

Despite the hand having seven cards, scores are based on up to five cards.

The score of a given hand is the best score the hand is eligible for from the following table:

| Name | Condition | Score |
|-|-|-|
| Four of a Kind | 4 cards of same rank | 2000 |
| Full House | 3 cards of one rank + 2 cards of another rank | 120 |
| Flush | All 5 cards are same suit | 100 | 
| Three of a Kind | 3 cards of same rank | 50 |
| Two Pair | 2 cards of one rank + 2 cards of another rank | 25 |
| Pair | 2 cards of one rank | 10 |

This table is provided in `hand.py` as `HAND_SCORES`.

### Implementation

#### `Card`

We have given you a `Card` class with the following properties:

A card class will hold the information on a single card, its `suit`, and `rank`.

- `__init__(suit, rank)` takes in one of the defined class constants for `suit`, and a value which will be a string
 '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'K', 'Q', or 'A'.
- A method named `color()` that returns "red" if the suit is HEARTS or DIAMONDS, and "black" otherwise. This is used for display purposes, you won't need to use it directly.
- A `__repr__` method that returns a string with the type of card and suit appended together, for example:
  - `"4♥"` for a four of hearts.
  - `"K♦"` for a king of diamonds.

This class is inside `cards/card.py` if you want to examine it.

You'll need to implement the following classes:

#### `Deck`

Implement a `Deck` class, which should hold a collection of cards and be able to shuffle & deal the cards.

The `Deck` class must have at least the following attributes/methods/properties:

- `__init__()` should take no arguments, but should initialize your deck with all 52 cards. You should choose whichever data structure you feel works best here.
  - After initialization a deck contains 52 Cards: Each of '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'K', 'Q', 'A' in each of the 4 suits.
  - The cards should be shuffled. (Hint: you can call methods on `Deck` from within the constructor.)
  - You will also need a way to track the already dealt cards.
- Define a `__len__` method that returns the number of cards left in the deck. (You can then call `len(deck)` to get the number of cards left in the deck.)
- Define a `deal()` method that removes the top card from the deck and returns it.
- Define a `shuffle` method. This method shuffles the *already dealt* cards and places them at the bottom of the deck. It should not shuffle the undealt cards.
  - You may use `random.shuffle` to help implement this method.
  - https://docs.python.org/3/library/random.html#random.shuffle

Place this class inside `cards/deck.py`.

#### `Hand`

Implement a `Hand` class to represent a collection of cards. The `Hand` class must have the following attributes/methods/properties:

- The constructor should take no arguments.  It must define a public attribute named `cards` that will represent your collection of cards.  This attribute should be a `list of Card`
- The method `add(card)` should take a `Card` and add it to the hand.
- The method `reset()` should clear the cards in the hand.
- The method `discard(positions)` takes a list of positions (0-6), and will remove the given positions from the hand.

  - `discard([])` - Discard nothing.
  - `discard([0,6])` - First and last card in hand.
  - `discard([2,3,4])` - Discard 3rd, 4th, 5th cards.

Hint: Make sure you use the positions *before* discarding. As you `pop` from a list, the indices will change as cards shift forward.

- Finally, define a method named `score()` that should return (as a string) the best key from `HAND_SCORES` that applies to the hand.

**Note: Your code should make no assumptions about the size of the hand. The various methods should work regardless of if there are two cards in the hand or seven. You likely don't need to do anything special to ensure this, just be sure you don't hard-code assumptions about hand size anywhere.**

Place this class inside `cards/hand.py`.

##### Scoring Examples

You'll use the best hand that you can make using up to 5 out of the 7 cards.

For example, if you had a hand that contained:

- King of Hearts
- King of Clubs
- Jack of Hearts
- Jack of Clubs
- Queen of Hearts
- 5 of Spades
- 7 of Spades

That would make a "Two Pair", using the Kings and Jacks.

If the hand instead had:

- A of Hearts
- A of Clubs
- Jack of Hearts
- Jack of Clubs
- 2 of Hearts
- 3 of Hearts
- 4 of Hearts

This hand contains both a "Two Pair" and a "Flush" (the 5 Hearts).

"Flush" scores higher, so the function should return "Flush" and not "Two Pair".


### Putting It Together

As a final step, you will need to implement the game logic.

**There are no tests for the final game, instead we will play a few rounds of your game and look at your code for correctness. Be sure that you do the same!**

Open `cards/main.py` and complete the logic in the main function using the functionality of the classes you wrote.

Use, but do not modify the code given in `cards/utils.py` which provides functions which you will use to display the state of the game.

You can run your application by running `uv run python -m cards.main`.

**Be sure to test your program this way, as no test will capture this portion.**

We will run your game this way to play a game and make sure we can play and see the game follows the rules outlined above, updating our score until a game over.
