import random

def play_rps():
    choices = ["rock", "paper", "scissors"]
    user_score = 0
    comp_score = 0

    print("🎮 Rock-Paper-Scissors Game (Best of 5 Rounds) 🎮")

    for round_num in range(1, 6):
        print(f"\nRound {round_num}:")
        user_choice = input("Enter rock, paper, or scissors: ").lower()

        # Validate user input
        if user_choice not in choices:
            print("❌ Invalid choice. Try again.")
            continue

        comp_choice = random.choice(choices)
        print(f"Computer chose: {comp_choice}")

        # Decide winner
        if user_choice == comp_choice:
            print("⚖️ It's a tie!")
        elif (user_choice == "rock" and comp_choice == "scissors") or \
             (user_choice == "scissors" and comp_choice == "paper") or \
             (user_choice == "paper" and comp_choice == "rock"):
            print("✅ You win this round!")
            user_score += 1
        else:
            print("❌ Computer wins this round!")
            comp_score += 1

    # Final Result
    print("\n🏆 Final Results 🏆")
    print(f"Your Score: {user_score} | Computer Score: {comp_score}")

    if user_score > comp_score:
        print("🎉 Congratulations! You are the overall winner!")
    elif user_score < comp_score:
        print("😢 Computer wins the game!")
    else:
        print("⚖️ It's a tie overall!")

if __name__ == "__main__":
    play_rps()
