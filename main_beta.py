import random
import art
import time

def shuffle(old_deck):
    random.shuffle(cards)
    fresh_deck = cards
    return fresh_deck

def score_calc(hand):
    score = 0
    final = False
    while not final:
        if sum(hand) > 21:
            if 11 in hand:
                hand[hand.index(11)] = 1
            else:
                score = sum(hand)
                final = True
        else:
            score = sum(hand)
            final = True
    return score

def hit(hand):
    hand.append(deck.pop())
    return hand

def deal():
    hand = []
    hand = hit(hand)
    hand = hit(hand)
    return hand

def player_wins(chips):
    chips += bet
    print(f"\n\nPlayer hand: {player_hand} ({player_score})\nDealer hand: {dealer_hand} ({dealer_score})\n\nPlayer wins {bet} chips!\n")
    return chips

def dealer_wins(chips):
    chips -= bet
    print(f"\n\nPlayer hand: {player_hand} ({player_score})\nDealer hand: {dealer_hand} ({dealer_score})\n\nPlayer loses {bet} chips!\n")
    return chips

def push():
    print(f"\n\nPlayer hand: {player_hand} ({player_score})\nDealer hand: {dealer_hand} ({dealer_score})\n\nThat's a push, player wins 0 chips (but doesn't lose them either)\n")

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
deck = []
p_chips = 500
loop = True
print("\n" * 50 + art.logo)
input(
    "Welcome to the Blackjack table!\nThis casino uses 4 combined standard decks, shuffled when half have been used.\nMinimum bet is 20 chips.\n\nPress [enter] key to play")
while loop:
    print("\n" * 50)
    bet = int(input(f"Player has {p_chips} chips.\nHow much would you like to bet? (min: 20)\n"))
    if len(deck) < 104:
        deck = shuffle(deck)
        print("Shuffling cards...")
        time.sleep(1)
    player_hand = deal()
    dealer_hand = deal()
    player_score = score_calc(player_hand)
    dealer_score = score_calc(dealer_hand)
    p_bust = False
    d_bust = False
    p_stay = False
    d_stay = False
    p_bj = False
    d_bj = False
    print("Dealing...")
    time.sleep(1)
    print(f"Dealer top card: \n{dealer_hand[0]}")
    while not (p_bust or p_stay):
        print(f"\nPlayer hand: \n{player_hand}")
        if player_score == 21 and len(player_hand) == 2:
            print(f"score: {player_score}. BLACKJACK!")
            p_bj = True
            p_stay = True
            time.sleep(1)
        elif player_score < 22:
            p_hit = input(f"Total: {player_score}. Will you [hit] or [stay]?\n").lower()
            if p_hit == "hit":
                player_hand = hit(player_hand)
                player_score = score_calc(player_hand)
            else:
                p_stay = True
        else:
            p_bust = True
            print(f"Total: {player_score}. BUST!")
            time.sleep(1)

    if p_bust:
        p_chips = dealer_wins(p_chips)
    else:
        while not (d_bust or d_stay):
            print(f"\nDealer hand: \n{dealer_hand}")
            if dealer_score == 21 and len(dealer_hand) == 2:
                print(f"Total: {dealer_score}. BLACKJACK!\n")
                d_bj = True
                d_stay = True
                time.sleep(1)
            elif 16 < dealer_score < 22:
                d_stay = True
                print(f"Total: {dealer_score}. Dealer stands.\n")
                time.sleep(1)
            elif dealer_score <= 16:
                print(f"Total: {dealer_score}. Dealer hits.\n")
                dealer_hand = hit(dealer_hand)
                dealer_score = score_calc(dealer_hand)
                time.sleep(1)
            else:
                d_bust = True
                print(f"Total: {dealer_score}. BUST!\n")
                time.sleep(1)
        if p_bj:
            if d_bj:
                push()
            else:
                p_chips = player_wins(p_chips)
        elif d_bust:
            p_chips = player_wins(p_chips)
        elif player_score > dealer_score:
            p_chips = player_wins(p_chips)
        elif player_score < dealer_score:
            p_chips = dealer_wins(p_chips)
        elif player_score == dealer_score:
            push()
    replay = input(f"You have {p_chips} chips. Would you like to play another hand?\n").lower()
    if replay == "n" or replay == "no":
        loop = False