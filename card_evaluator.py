import random
from collections import Counter, namedtuple

# Make card data structure as named tuple
Card = namedtuple("Card", ["rank", "suit"])

class CardDeck:
    # ranks for face cards: J=11, Q=12, K=13, A=14 or A=1
    ranks = [rank for rank in range(2, 15)]
    suits = "spades diamonds clubs hearts".split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits
                                        for rank in self.ranks]
        
        # shuffle deck first
        random.shuffle(self._cards)

    def __len__(self) -> int:
        return len(self._cards)

    def __getitem__(self, position) -> Card:
        return self._cards[position]

    def checkDeck(self) -> None:
        for card in self._cards:
            print(f"Suit: {card.suit}, Rank: {card.rank}")

    # deal n cards from the deck 
    def deal(self, n=5) -> list[tuple]:
        dealt_cards = [self._cards.pop() for i in range(n)]
        return dealt_cards

    def checkDeal(self, dealt_cards) -> None:
        # Show hole cards
        for card in dealt_cards:
            print(f"Hole suit: {card.suit}, Hole rank: {card.rank}")

# evaluates a 5 card board
def five_card_evaluator(board):  
    is_straight = False
    is_flush = False

    # Count # of matching ranks then turn into freq_pattern list
    rank_counter = Counter(card.rank for card in board)

    # ranks in order from board, list of suits and the freq pattern
    ordered_ranks = sorted(rank_counter, key=lambda r: (rank_counter[r], r), reverse=True)
    suits = [card.suit for card in board]
    freq_pattern = sorted(rank_counter.values(), reverse=True)
    

    # check if all suits in board match
    if len(set(suits)) == 1:
        is_flush = True

    # check if board is straight (consider wheel):
    if len(freq_pattern) == len(board):
        # consider two cases: regular and wheel
        if max(ordered_ranks) - min(ordered_ranks) == 4:
            is_straight = True
            straight_high = max(ordered_ranks)

        elif set(ordered_ranks) == {14, 2, 3, 4, 5}:
            is_straight = True
            straight_high = 5


    # 8th: straight flush
    if is_straight and is_flush:
        return (8, straight_high)

    # 7th: four of a kind
    if freq_pattern == [4, 1]:
        return (7, *ordered_ranks) 
    
    # 6th: full house
    if freq_pattern == [3, 2]:
        return(6, *ordered_ranks)
    
    #5th: flush
    if is_flush:
        return (5, *ordered_ranks)
    
    # 4th: straight
    if is_straight:
        return (4, straight_high)

    # 3rd: trips
    if freq_pattern == [3, 1, 1]:
        return (3, *ordered_ranks)

    # 2nd: two pair
    if freq_pattern == [2, 2, 1]:
            return (2, *ordered_ranks)

    #1st: single pair
    if freq_pattern == [2, 1, 1, 1]:
            return (1, *ordered_ranks)

    # 0th hand: high Card
    return(0, *ordered_ranks)



# create instance of deck of cards
deck = CardDeck()
hole = deck.deal(2)
board = deck.deal(5)
deck.checkDeal(hole)
print(five_card_evaluator(board))
