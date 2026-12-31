import random

print("=" * 45)
print("       ROCK - PAPER - SCISSORS GAME")
print("=" * 45)

print("\nGAME RULES:")
print("Rock beats Scissors")
print("Scissors beats Paper")
print("Paper beats Rock")

user_score = 0
computer_score = 0
tie_score = 0

choices = ["rock", "paper", "scissors"]

while True:

    print("\nChoose your option:")
    user_choice = input("Enter Rock, Paper, or Scissors: ").lower().strip()

    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(choices)

    print("\nYour Choice     :", user_choice.capitalize())
    print("Computer Choice :", computer_choice.capitalize())

    if user_choice == computer_choice:
        print("\nRESULT: IT'S A TIE!")
        tie_score += 1

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("\nRESULT: YOU WIN!")
        user_score += 1

    else:
        print("\nRESULT: COMPUTER WINS!")
        computer_score += 1

    print("\n========== SCOREBOARD ==========")
    print("Your Score     :", user_score)
    print("Computer Score :", computer_score)
    print("Ties           :", tie_score)
    print("================================")

    play_again = input("\nPlay Again? (yes/no): ").lower().strip()

    if play_again != "yes":
        break

print("\n========== FINAL SCORE ==========")
print("Your Final Score     :", user_score)
print("Computer Final Score :", computer_score)
print("Total Ties           :", tie_score)

if user_score > computer_score:
    print("\nCongratulations! You won the game!")
elif computer_score > user_score:
    print("\nComputer won the game!")
else:
    print("\nThe game ended in a draw!")

print("\nThank you for playing!")
print("=" * 45)