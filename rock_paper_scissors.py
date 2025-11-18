import random

def play_game():
  options = ["rock", "paper", "scissors"] 
  #User's input
  user_choice= str(input("Please enter a choice (rock, paper, scissors)"))
  
  if user_choice not in options: 
    print("Please choose Rock, Paper, or Scissors")
    return

  #Making sure it is lowercase
  lowercase_text = user_choice.lower() 

  #Computers Choice
  computer_choice = random.choices

  #Options for Winning
  if user_choice == computer_choice:
      print("It's a tie!")
  elif user_choice == "rock":
      if computer_choice == "scissors":
          print("Rock smashes scissors. You win!")
      else:
          print("Paper covers rock. You lose!")
  elif user_choice == "paper":
      if computer_choice == "rock":
          print("Paper covers rock. You win!")
      else:
          print("Scissors cuts paper. You lose!")
  elif user_choice == "scissors":
      if computer_choice == "paper":
          print("Scissors cuts paper. You win!")
      else:
          print("Rock smashes scissors. You lose!")
play_game()

