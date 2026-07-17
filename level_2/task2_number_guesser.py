import random
number = random.randint(1,100)

while True :
    guess = int(input("guess a number between 1 and 100 :"))

    if guess == number :
        print(" congratulations! you guessed the correct number")
        break
    elif guess < number :
        print("your guess is too low.Try again!")
    else:
        print("your guess is too high,Try again!")

