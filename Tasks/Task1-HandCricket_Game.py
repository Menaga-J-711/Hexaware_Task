#The first task is building a hand cricket game using python.
# use only loopings and decision making statements
#This code consist with for loop and 6 balls for each player



print()
print("---- Welcome to Hand Cricket Game ----")
print()

#Entering player names

player1_name = input("Enter Player-1 Name : ")
player2_name = input("Enter Player-2 Name : ")


print()
#Deciding Bats Man

print("Enter Number between 1-6 for Toss")
print()

p1_num= int(input(f"Enter {player1_name}'s Toss number : "))
p2_num =int(input(f"Enter {player2_name}'s Toss number : "))
while(p1_num == p2_num):
    print("Same inputs are Given Try Again!!!")
    p1_num= int(input(f"Enter {player1_name}'s Toss number : "))
    p2_num =int(input(f"Enter {player2_name}'s Toss number : "))


#Declaring BatsMan
if(p1_num != p2_num):
    if(p1_num>p2_num):
        batsman = player1_name
        bowler  = player2_name
        print()
        print("Bats Man : ",batsman)
        print("Bowler   : ",bowler)
    else:
        batsman = player2_name
        bowler  = player1_name
        print()
        print("Bats Man : ",batsman)
        print("Bowler   : ",bowler)

    print()


    #Counting Runs for BatsMan
    print("----Each player have 6 balls----")
    # print()

    batsman_RunCount = 0 
    for i in range(1,7):
        print()
        print("Enter both player runs for ball ",i)
        bats_man_run = int(input(f"Enter {batsman}'s Run : "))
        bowler_run = int(input(f"Enter {bowler}'s Run : "))
        if(bats_man_run == bowler_run):
            print("Bats Man", batsman, "RUN OUT !!!")
            break
        else:
            batsman_RunCount += bats_man_run

    #Printing BatsMan Score       
    print()
    print(batsman,"'s Score : ",batsman_RunCount)
    print()

    #Fixing Target To win

    target = batsman_RunCount+1
    print()
    print("Second Innings ")
    print("------Target to win : ",target,"------")
    print()
    
    print("Bats Man : ",bowler)
    print("Bowler   : ",batsman)

    #Counting Runs for Bowler
    print()
    bowler_RunCount =0
    for i in range(1,7):
        print()
        print("Enter Runs for both Players for ball ",i)
        bowler_run   = int(input(f"Enter {bowler}'s Run : "))
        bats_man_run = int(input(f"Enter {batsman}'s Run : "))
        
        if(bowler_run == bats_man_run):
            print(bowler,"RUN OUT !!!")
            break
        # elif(bowler_RunCount > target):
        #     print()
        #     print("Target Reached ",bowler, "WON THE GAME !!!")
        #     break
        else:
            bowler_RunCount += bowler_run

    #Printing Bowlers Score
    print()
    print(bowler,"'s Score : ",bowler_RunCount)
    print()

    #Evaluating the Winner
    if(batsman_RunCount> bowler_RunCount): 
        print(batsman,"WON THE GAME !!!\n ",bowler,"LOST THE GAME !!!")
    else:
        print(bowler,"WON THE GAME !!!\n ",batsman,"LOST THE GAME !!!")
