import random

print("Welcome to Rock Paper Scissors!")

rules = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

while True:
    player_score = 0
    computer_score = 0

    print("\nBest of 5 Game!")
    print("First to 3 points wins.")

    while player_score < 3 and computer_score < 3:
        player = input("\nChoose rock, paper, or scissors (r/p/s): ").lower().strip()

        choices = {
            "r": "rock",
            "p": "paper",
            "s": "scissors"
        }

        if player in choices:
            player = choices[player]

        if player not in rules:
            print("Invalid choice! Please try again.")
            continue

        computer = random.choice(["rock", "paper", "scissors"])

        print("You chose:", player)
        print("Computer chose:", computer)

        if player == computer:
            print("It's a tie!")
        elif rules[player] == computer:
            player_score += 1
            print("You win this round!")
        else:
            computer_score += 1
            print("Computer wins this round!")

        print("Score - You:", player_score, "| Computer:", computer_score)

    if player_score == 3:
        print("\nCongratulations! You won the game!")
    else:
        print("\nComputer won the game!")

    rematch = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if rematch not in ["yes", "y"]:
        print("Thanks for playing!")
        break
