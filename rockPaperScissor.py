import random
from colorama import init, Fore, Style

init(autoreset=True)

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
     _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = {
    "rock": rock,
    "paper": paper,
    "scissors": scissors
}

def determine_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "win"
    else:
        return "lose"

def display_choice(player, label):
    print(f"{label} chose: {player}")
    print(game_images[player])

def play_game():
    print(Fore.CYAN + 'Welcome to the game of Rock, Paper, and Scissors!')
    print("Rules: Rock beats Scissors, Scissors beat Paper, and Paper beats Rock.")

    player_score = 0
    computer_score = 0

    while True:
        player = input("\nChoose rock, paper or scissors (or type 'exit' to quit): ").lower()

        if player == 'exit':
            print(Fore.YELLOW + f"\nFinal Scores → You: {player_score}, Computer: {computer_score}")
            break

        if player not in game_images:
            print(Fore.RED + "Invalid choice. Try again.")
            continue

        computer = random.choice(list(game_images.keys()))

        display_choice(player, "You")
        display_choice(computer, "Computer")

        result = determine_winner(player, computer)

        if result == "draw":
            print(Fore.YELLOW + "It's a draw!")
        elif result == "win":
            print(Fore.GREEN + "You win!")
            player_score += 1
        else:
            print(Fore.RED + "You lose!")
            computer_score += 1

        print(Fore.BLUE + f"Score → You: {player_score} | Computer: {computer_score}")

if __name__ == "__main__":
    play_game()