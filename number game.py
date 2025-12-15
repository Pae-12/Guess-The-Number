import random
number = random.randint(1, 100)

def welcome_message():
    print(" " * 10, "G U E S S   T H E   S E C R E T   N U M B E R    G A M E")
    print("Figure out the secret number from 1 to 100 before you run out of chances!")
    print("\n")
    print("[Easy Level: 7 chances]")
    print("[Medium Level: 5 chances]")
    print("[Difficult Level: 3 chances]")

# Procedure fot the main game.
# It takes 3 arguements: chances, chances_used and guess
def main_game(chances, chances_used, guess):
    while not (chances == 0):
        guess = int(input("What's your guess? (1-100) : "))
        # Hints
        if guess > number:
            print("Incorrect! Go Lower")
        elif guess < number:
            print("Incorrect! Go Higher")
        print()
        chances -= 1
        chances_used += 1
        # Returns to the main program when the number is correctly guessed
        if guess == number:
            break
        print()
    if chances == 0 and guess != number:
        print(f"You lost! The number was {number}.")
    elif guess == number:
        print(f"You won! The number was {number}. You guessed it in {chances_used} tries")

again = "Y"
while again == "Y":
    # Printing the welcome message
    welcome_message()
    print("\n")


# Setting the difficulty level
    level = input("Which level do you choose to play? (Easy, Medium, Difficult): ")
    level = level.lower()


#Assigning the chances accordingly
    if level == "easy":
        chances = 7
    elif level == "medium":
        chances = 5
    elif level == "difficult":
        chances = 3

    guess = 0
    chances_used = 0

    main_game(chances, chances_used, guess)
    again = input("Do you want to play another round? Y/N ")
    print("\n")




