# The second task is building a normal Hand Cricket game using Python.
# Use only looping and decision making statements.
# There is no maximum number of balls.
# The innings continues until the batsman gets out.


print()
print("---- Welcome to Hand Cricket Game ----")
print()


# Entering player names

player1_name = input("Enter Player-1 Name : ")
player2_name = input("Enter Player-2 Name : ")

print()


# Player 1's Innings

print("----", player1_name, "is Batting ----")
print()

player1_score = 0

while True:

    player1_run = int(input(f"Enter {player1_name}'s Run  : "))
    player2_run = int(input(f"Enter {player2_name}'s Run  : "))

    if player1_run == player2_run:
        print()
        print(player1_name, "RUN OUT !!!")
        break
    else:
        player1_score += player1_run
        print("Current Score :", player1_score)

print()
print(player1_name, "'s Final Score :", player1_score)
print()


# Player 2's Innings

print("----", player2_name, "is Batting ----")
print()

player2_score = 0

while True:

    player2_run = int(input(f"Enter {player2_name}'s Run  : "))
    player1_run = int(input(f"Enter {player1_name}'s Run  : "))

    if player2_run == player1_run:
        print()
        print(player2_name, "RUN OUT !!!")
        break
    else:
        player2_score += player2_run
        print("Current Score :", player2_score)

print()
print(player2_name, "'s Final Score :", player2_score)
print()


# Comparing Scores

print("---------- FINAL RESULT ----------")
print()
print(player1_name, "Score :", player1_score)
print(player2_name, "Score :", player2_score)
print()

if player1_score > player2_score:
    print(player1_name, "WON THE GAME !!!")
elif player2_score > player1_score:
    print(player2_name, "WON THE GAME !!!")
else:
    print("MATCH DRAW !!!")