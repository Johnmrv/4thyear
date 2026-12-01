import random

secret_num = random.randint(1,20)
attempts = 0
guess = 0

while guess != secret_num:
    try:   
        guess = int(input("Guess a number between 1 and 20: "))
    except ValueError:
        print("Invalid input! Please enter a whole number.")
        continue
    
    attempts += 1

    if guess > secret_num:
        print("Too high")
    elif guess < secret_num:
        print("Too Low")
    else:
        print("Correct!")

print()
print("Total attempts:", attempts)





