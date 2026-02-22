import random


def get_choices():
  player_choice = input("Enter a choice(rock, paper, scissors): ")

  options = ["rock", "paper", "scissors"]
  computer_choice =  random.choice(options)

  choices = {"player": player_choice, "computer": computer_choice}

  return choices

def check_win(player_choice, computer_choice):
  print(f"You chose:  {player_choice} , computer chose: {computer_choice}")
  if player_choice == computer_choice:
   return "It's a draw"
  elif player_choice == "rock" and computer_choice == "scissors":
      return "You win!"
  elif player_choice== "scissors" and computer_choice == "rock":
      return "You lose"
  elif player_choice == "paper" and computer_choice == "rock":
      return "You win!"
  elif player_choice== "rock" and computer_choice == "paper":
      return "You lose"
  elif player_choice == "scissors" and computer_choice == "paper":
      return "You win!"
  elif player_choice== "paper" and computer_choice == "scissors":
      return "You lose"
  else:
      return "Wrong input"




choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)