import random

# 11 is an Ace. The three extra 10s are J, Q and K.
CARDS = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

def deal_card():
    return random.choice(CARDS)

def calculate_score(hand):
    score = sum(hand)
    aces = hand.count(11)
    # Turn Aces from 11 into 1, one at a time, until we're no longer over 21
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1
    return score

def ask_hit():
    while True:
        answer = input("Hit or stand? (h/s): ").lower().strip()
        if answer in ("h", "s"):
            return answer == "h"
        print("Please type h or s.")

def play_round():
    player = [deal_card(), deal_card()]
    dealer = [deal_card(), deal_card()]

    # Player's turn
    while True:
        player_score = calculate_score(player)
        print(f"\nYour cards: {player}  (score: {player_score})")
        print(f"Dealer's first card: {dealer[0]}")

        if player_score > 21:
            print("You went over 21. You lose!")
            return
        if player_score == 21:
            print("21!")
            break
        if ask_hit():
            player.append(deal_card())
        else:
            break

    # Dealer's turn: must draw until 17 or more
    while calculate_score(dealer) < 17:
        dealer.append(deal_card())

    dealer_score = calculate_score(dealer)
    print(f"\nYour final hand:   {player}  (score: {player_score})")
    print(f"Dealer's final hand: {dealer}  (score: {dealer_score})")

    if dealer_score > 21:
        print("Dealer went over. You win!")
    elif player_score > dealer_score:
        print("You win!")
    elif player_score == dealer_score:
        print("It's a draw.")
    else:
        print("Dealer wins.")

print("Welcome to Blackjack!")

while True:
    play_round()
    again = input("\nPlay again? (y/n): ").lower().strip()
    if again != "y":
        print("Thanks for playing!")
        break