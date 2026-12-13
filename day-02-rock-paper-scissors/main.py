import random

choices = ["rock", "paper", "scissors"]

# Each key beats its value
beats = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

player_score = 0
computer_score = 0

print("Rock, Paper, Scissors! First to 2 wins.")

while player_score < 2 and computer_score < 2:
    player = input("\nrock, paper or scissors? ").lower().strip()

    if player not in choices:
        print("That's not a valid choice, try again.")
        continue

    computer = random.choice(choices)
    print(f"Computer chose {computer}.")

    if player == computer:
        print("It's a tie!")
    elif beats[player] == computer:
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score: You {player_score} - {computer_score} Computer")

if player_score == 2:
    print("\nYou won the match!")
else:
    print("\nThe computer won the match.")