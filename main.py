# refactorizing --> modularization and dont repeat yourself


import random
#constants
SCISSOR = "s"
PAPER = "p"
ROCK = "r"

#DRY: Dont Repeat Yourself
emojis = {SCISSOR:"✂️",PAPER:"📃",ROCK:"🪨"}
choices = tuple(emojis.keys())

#refactorizing: modulerazing code

def get_user_choice():
    while True:
        user_choice = input("Enter your choice (s/p/r): ").lower()
        if user_choice in choices:
            return user_choice
        else:
            print("Invalid choice")

def display_user_choice(user_choice,computer_choice):
    print(f"Computer's choice is {emojis[computer_choice]}")
    print(f"User's choice is {emojis[user_choice]}")

def determine_winner(computer_choice,user_choice):
    while True:
        if (user_choice == SCISSOR and computer_choice == PAPER) or\
            (user_choice == "p" and computer_choice==ROCK) or\
            (user_choice=="r" and computer_choice=="s"):
            print("You win!!")
            break
        elif(user_choice == computer_choice):
            print("DRAW!!")
            break
        else:
            print("You lost!!")
            break

def get_continue():
    should_continue = input("Do you want to continue?(Y/N): ").lower()
    return should_continue
    
def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(choices)
        display_user_choice(user_choice,computer_choice)
        determine_winner(computer_choice,user_choice)   
        while True:
            continue1 = get_continue()
            if (continue1 != "n" and continue1 != "y"):
                print("Yes or NO?: ")
                continue
            else:
                break
        if continue1 == "y":
            continue
        else:
            print("Exiting....")
            break
            
     

play_game()