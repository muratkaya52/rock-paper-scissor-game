import random

user_score = 0
computer_score = 0

while user_score < 3 and computer_score < 3:
    user = input("\nEnter your choice (rock, paper, scissor): ").lower().strip()
    computer = random.choice(["rock", "paper", "scissor"])

    print("Computer chose:", computer)

    if user == computer:
        print("Draw!")

    elif user == "rock":
        if computer == "paper":
            print("You lose!")
            computer_score += 1
        elif computer == "scissor":
            print("You win!")
            user_score += 1

    elif user == "paper":
        if computer == "scissor":
            print("You lose!")
            computer_score += 1
        elif computer == "rock":
            print("You win!")
            user_score += 1

    elif user == "scissor":
        if computer == "rock":
            print("You lose!")
            computer_score += 1
        elif computer == "paper":
            print("You win!")
            user_score += 1

    else:
        print("Invalid choice! Try again.")

    print(f"Score -> You: {user_score} | Computer: {computer_score}")

print("\n--- GAME OVER ---")
if user_score == 3:
    print("Congratulations! You won the tournament!")
else:
    print("Computer won the tournament!")