# Rock Paper Scissors Game
import random

def play_rock_paper_scissors():
    print("=== Rock Paper Scissors Game ===")
    print("Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock\n")
    
    while True:
        print("Rock")
        print("Paper")
        print("Scissors")
        
        user_choice = input("\nEnter your choice (rock/paper/scissors): ").strip().lower()
        
        if user_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice! Please try again.")
            continue
        
        choices = ['rock', 'paper', 'scissors']
        computer_choice = random.choice(choices)
        
        print(f"Computer chose: {computer_choice}")
        
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'scissors' and computer_choice == 'paper') or \
             (user_choice == 'paper' and computer_choice == 'rock'):
            print("You win!")
        else:
            print("You lose!")
        
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    play_rock_paper_scissors()
