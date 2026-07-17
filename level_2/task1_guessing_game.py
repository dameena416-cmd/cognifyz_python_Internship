import random
secret_number = random.randint(1, 10)
print("welcome tonthe Guessing Game!")
print("Guess a number between 1 and 10")

while True :
    guess=int(input("enter your guess :"))

    if guess == secret_number:
        print("congratulations! you guessed the correct number.")
        break
    elif guess < secret_number:
        print("Too Low!Try Again.")
    else:
        print("Too High! Try Again.")
        