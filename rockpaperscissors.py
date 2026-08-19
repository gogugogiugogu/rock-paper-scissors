import random

print("Welcome to the rock paper scissors game!")
while True:
    print("Choose your move: rock (R), paper (P), or scissors (S).")
    player_move = input("Your choice: ").lower()

    if player_move not in ["r", "p", "s"]:
        print("Invalid choice! Please choose rock (R), paper (P), or scissors (S).")
        continue

    computer_move = random.choice(["r", "p", "s"])

    print(f"Computer chose: {computer_move}")

    if player_move == computer_move:
        print("It's a tie!")
    elif (player_move == "r" and computer_move == "s") or \
         (player_move == "p" and computer_move == "r") or \
         (player_move == "s" and computer_move == "p"):
        print("You win!")
    else:
        print("You lose!")
