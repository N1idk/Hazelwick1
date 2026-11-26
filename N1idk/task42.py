score = 0
import random
num = random.randint(0,100)

while True:
    guess = int(input("Guess the number! : "))
    if guess == num:
        print("Bang on!")
        break
    elif guess > num:
        print("Too Low!")
    elif guess < num:
        print("Too high!")