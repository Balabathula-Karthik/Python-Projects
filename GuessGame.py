import random
#Ask for range from user
range = input("Enter Range:").split()
lowerBound = int(range[0])
upperBound = int(range[1])
mysteryNumber = random.randint(lowerBound,upperBound)
isContinue = True
guessCounter = 0
#Game Logic
while(isContinue):
    userGuess = int(input("Guess the Number:"))
    guessCounter+=1
    if userGuess == mysteryNumber:
        isContinue = False
    else:
        if userGuess>mysteryNumber:
            print("Guessed Too High")
        else:
            print("Guessed Too Low")

print(guessCounter)


