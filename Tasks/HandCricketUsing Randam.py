#Task -1 To Build a Python program for making the hand cricket game using only loops and decision makings

#using random module for interactive
import random


print()
print("---- Welcome to Hand Cricket Game ----")
print()


# Getting the player's name

player_name = input("Enter Player Name : ")

print()
print("You are going to play against Computer.")
print()


# FIRST INNINGS


print("---- First Innings ----")
print()
print(player_name, "is Batting")
print("Computer is Bowling")
print()

player_score = 0


# The loop continues until the player gets out

while True:

    

    player_run = int(input("Enter your Run (1-6) : "))

    # Computer generates a random number between 1 and 6

    computer_run = random.randint(1, 6)

    print("Computer's Run :", computer_run)
    # Checking whether both numbers are same
    if player_run == computer_run:

        print()
        print(player_name, "RUN OUT !!!")
        break

    else:

        # If numbers are different,player's number is added to the score

        player_score += player_run

        print("Your Current Score :", player_score)

    print()


# Displaying player's final score

print()
print(player_name, "'s Final Score :", player_score)
print()


# SECOND INNINGS


print("---- Second Innings ----")
print()
print("Computer is Batting")
print(player_name, "is Bowling")
print()

computer_score = 0


# The loop continues until the computer gets out or computer reached the player's score

while True:

    # Computer generates a random batting number

    computer_run = random.randint(1, 6)
    player_run = int(input("Enter your Run (1-6) : "))
    print("Computer's Run :", computer_run)
    if computer_run == player_run or computer_run >player_score:

        print()
        print("Computer RUN OUT !!!")
        break

    else:

        # If numbers are different,
        # computer's number is added to its score

        computer_score += computer_run

        print("Computer's Current Score :", computer_score)

    print()


# Displaying computer's final score

print()
print("Computer's Final Score :", computer_score)
print()


# -------------------------------------------------
# FINAL RESULT
# Comparing both scores
# -------------------------------------------------

print("---------- FINAL RESULT ----------")
print()

print(player_name, "Score :", player_score)
print("Computer Score :", computer_score)
print()


if player_score > computer_score:

    print(player_name, "WON THE GAME !!!")

elif computer_score > player_score:

    print("COMPUTER WON THE GAME !!!")

else:

    print("MATCH DRAW !!!")