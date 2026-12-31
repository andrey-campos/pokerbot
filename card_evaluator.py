import random, math
from itertools import combinations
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
            print(f"suit: {card.suit}, rank: {card.rank}")

# evaluates a 5 card board -> returns a tuple telling us hand rank and then
# the 6 cards specific rank
def five_card_evaluator(board) -> tuple:  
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

# returns a tuple of the best 5-card combo of community + board cards
def seven_card_evaluator(board, hole) -> tuple:
    # add all cards to a seven card board

    seven_card_board = board + hole

    # all possible 5 card combinations with our hole + board
    hands = [five_card_evaluator(five_card_hand) for five_card_hand in 
               combinations(seven_card_board, 5)]

    # return best hand 
    best_hand = max(hands)
    return best_hand

# inferior equity calculator which includes randomness from MC
def mc_equity_calc(board, hero_hand, iters=10000) -> float: 
    # generate a new deck and remove board and hero_hand cards
    deck = CardDeck()
    deck = [card for card in deck if card not in hero_hand + board]

    hero_wins = 0 
    ties = 0 

    # your hand to be comapred against opponent 
    hero_score = seven_card_evaluator(board, hero_hand)

    for _ in range(iters):
        # randomly sample without replacement opponent hole cards
        opponent_hand = random.sample(deck, 2)
        opponent_score = seven_card_evaluator(board, opponent_hand)

        if hero_score > opponent_score: 
            hero_wins += 1
        elif hero_score == opponent_score:
            ties += 1

    equity = (hero_wins + (0.5 * ties)) / iters
    return equity 

# exact equity calc 
def exact_equity_calc(board, hero_hand) -> float:
    # generate a new deck and remove board and hero_hand cards
    deck = CardDeck()
    deck = [card for card in deck if card not in hero_hand + board]

    hero_wins = 0 
    ties = 0 

    # your hand to be compared against opponent 
    hero_score = seven_card_evaluator(board, hero_hand)

    # pass in all combinations of possible opponent hands
    for opponent_hand in combinations(deck, 2):
        opponent_score = seven_card_evaluator(board, list(opponent_hand))

        if hero_score > opponent_score: 
            hero_wins += 1
        elif hero_score == opponent_score:
            ties += 1
    # calculate the average by number of possible combinations made from opp's hand
    equity = (hero_wins + (0.5 * ties)) / math.comb(len(deck), 2)
    return equity 

# generates a random board for number of iters to determine a hand v hand equity
def mc_hand_v_hand(hero_hand, opponent_hand, iters=10000, reveal_stats=False) -> tuple[float, float]: 
    # get rid of both hands in deck
    deck = CardDeck()
    deck = [card for card in deck if card not in hero_hand + opponent_hand]

    hero_wins = 0 
    ties = 0 

    # generate iter number of boards and run hand v hand
    for _ in range(iters):
        board = random.sample(deck, 5)
        hero_score = seven_card_evaluator(board, hero_hand)
        opponent_score = seven_card_evaluator(board, opponent_hand)

        if hero_score > opponent_score:
            hero_wins += 1
        elif hero_score == opponent_score:
            ties += 1

    hero_equity = (hero_wins + 0.5 * ties) / iters
    opponent_equity = 1 - hero_equity

    if reveal_stats:
        print(f"--The Hero Hand is: {hero_hand}--")
        print(f"--The Opponent Hand is: {opponent_hand}--")
        print(f"Hero hand has {hero_equity:.2%} chance of winning")
        print(f"Opponent hand has {opponent_equity:.2%} chance of winning")


        
    return hero_equity, opponent_equity





# create instance of deck of cards
deck = CardDeck()
hole = deck.deal(2)
board = deck.deal(5)

# quick test-run of the program
print(f"--Check the Hole Cards--")
deck.checkDeal(hole)

print(f"--Checking the Board Cards--")
deck.checkDeal(board)

print(f"Board rank: {five_card_evaluator(board)}")

print(f"Board+Community, Best possible hand: {seven_card_evaluator(board, hole)}")

print(f"Check monte carlo hand equity: {mc_equity_calc(board, hole)}")

print(f"Check exact hand equity: {exact_equity_calc(board, hole)}")

# Pocket Aces v Pocket Kings test: (known. to be 82/18)
hero_hand = [Card(rank=14, suit="spades"), Card(rank=14, suit="diamonds")]
opponent_hand = [Card(rank=13, suit="spades"), Card(rank=13, suit="diamonds")]

print(f"Check MC calculating hand v hand: {mc_hand_v_hand(hero_hand, opponent_hand, reveal_stats=True)}")