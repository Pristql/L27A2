import random
while True:
    user_action=input("Enter a choice(Rock, Paper, or Scissors)")
    possible_actions=["rock", "paper", "scissors"]
    computer_action=random.choice(possible_actions)
    print(f"You chose {user_action}, computer chose {computer_action}.")
    
    if user_action==computer_action:
        print(f"Both players selected{user_action}. Its a tie")
    elif user_action=="rock":
        if computer_action=="scissors":
            print("You win, rock smashes scissors")
        else:
            print("Paper covers rock, you lose")
    elif user_action=="paper":
        if computer_action=="rock":
            print("Paper covers rock, you win")
        else:
            print("Scissors cuts paper, you lose")
    elif user_action=="scissors":
        if computer_action=="paper":
            print("Scissors cut paper, you win")
        else:
            print("Rock smashes scissors, you lose")
    play_again=input("Play again? (y/n)")
    if play_again != "y":
        break      