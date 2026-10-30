print("Hello world!")
print("Ronaldo 7")

secret = 7
guessNumber = int(input("Enter Number to Guess: "))

print(guessNumber)
if(guessNumber == secret):
    print("you're guessed.")
elif(guessNumber <secret):
    print("your guess is less than.")
elif(guessNumber>secret):
    print("your guess is great than.")