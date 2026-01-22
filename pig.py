import random 

# creating a function roll which will roll out random numbers of the die

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll

value = roll()

# Asking input from the user about the no of players that will be playing the game. minimum number of players is 2.

while True:
    players = input("enter the number of players (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2<=players<=4:
            break
        else:
            print("Please enter a number between 2-4")
    else: 
        print("Invalid! Please enter a number")

#Game begins!


max_score = 50
player_scores =[0 for _ in range(players)]

while max(player_scores) < max_score:

    for player_idx in range(players):
        print("\nPlayer number", player_idx +1, "turn has just started! \n")
        print("Your total score is:", player_scores[player_idx])
        current_score = 0

        while True:
            should_roll = input("would you like to roll(y)")
            if should_roll.lower() != "y":
                break
            value = roll()
            if value == 1:
                print("you rollled 1! Turn done")
                current_score=0
                break
            else:
                print("you rolled a: ", value)
    
                current_score = current_score + value 
                print ("Your Current Score is",current_score)

    #final score calculation

    player_scores[player_idx] += current_score
    print("Your total score is:", player_scores[player_idx] )
    break 
    


max_score = max(player_scores)

winning_idx =player_scores.index(max_score)
print ("player", winning_idx+1, "is the winner with a score of ", max_score)