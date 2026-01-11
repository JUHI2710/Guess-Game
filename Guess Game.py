import random
randNum=random.randint(1,100)

userGuess=None
guess=0

while(userGuess!=randNum):
    userGuess=int(input("Enter your guess: "))
    guess+=1
    if(userGuess==randNum):
        print("You guessed it right")
    else:
        if(userGuess>randNum):
            print("You guessed it wrong. Enter a smaller number")
        else:
            print("You guessed it wrong. Enter a larger number")

print(f"You guessed the number in {guess} guesses")
with open("highscore.txt", "r") as f:
    highscore=int(f.read())

if(guess<highscore):
    print("You have broken the high score!")
with open("highscore.txt", "w") as f:
    f.write(str(guess))