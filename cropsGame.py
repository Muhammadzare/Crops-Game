import random

outcome = {7:"WON", 11:"WON", 2:"LOST", 3:"LOST",
           12:"LOST"}

def main(sum_s):
    game_status = "CONTINUE"
    myPoint = 0

    for key, value in outcome.items():
        if(key == sum_s):
            game_status = value
    
    myPoint = sum_s
    print("Point is: ", myPoint)
    while(game_status == "CONTINUE"):
        sum_ = rollDice()
        if(sum_ == myPoint):
            game_status == "WON"
            break
        else:
            if(sum_ == 7):
                game_status = "LOST"
                
    if(game_status == "WON"):
        print("Player Won")
        print("\r")
    else:
        print("player Lost")
        print("\r")

def rollDice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    worksum = die1 + die2
    print("Player roolled " , die1 , "+" , die2 , "=" , worksum)
    return worksum

sum_score = rollDice()
main(sum_score)