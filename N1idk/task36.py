import random

number = random.randint(1, 100)

score = 0
while score < 10:
    guess = int(input("Guess a number between 1 and 100: "))

    if guess == number:
        print("You win!")
        break
    elif guess > number:
        print("Too high!")
    else:
        print("Too low!")
    score += 1
else:
    print(f"You lose,you have used all your attempts. The number was... {number}!")

