#Dice game
import random

def dice_game():
    player_score = 0
    computer_score = 0

    print("Welcome to Dice Game (Player vs Computer)")

    while True:
        choice = input("\nRoll the dice? (yes/no): ").lower()

        if choice != "yes":
            break

        player_roll = random.randint(1, 6)
        computer_roll = random.randint(1, 6)

        print("You rolled:", player_roll)
        print("Computer rolled:", computer_roll)

        if player_roll > computer_roll:
            print("You win this round!")
            player_score += 1
        elif player_roll < computer_roll:
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a tie!")

        print("Score -> You:", player_score, "| Computer:", computer_score)

    print("\nFinal Score")
    print("You:", player_score, "| Computer:", computer_score)

    if player_score > computer_score:
        print("You are the overall winner!")
    elif player_score < computer_score:
        print("Computer wins the game!")
    else:
        print("Game is a draw!")

dice_game()