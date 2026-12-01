import index as ind

print(ind.name)
print(ind.age)
ind.greet()

print()
from index import name as n, greet as g

print(n)
g()

import index as ind
# areaCircle = ind.pi * ind.pow(ind.radius, 2)
# print(f"The area of circle with a radius {ind.radius} is {areaCircle:.2f}")

print(ind.sqrt(25))
print(ind.sqrt(30))
print(ind.sqrt(16))
print(ind.sqrt(20.5))

from datetime import datetime as dt

now = dt.today()
print(now)

from datetime import date

nows = date.today()
print(nows)

from datetime import datetime, timedelta

today = datetime.now()

one_week = timedelta(weeks=1)

next_week = today + one_week

print(f"Today: {today}")
print(f"Next week's date is {next_week}")

print()

td = datetime.now()

print(td)
print(td.year)
print(td.month)
print(td.day)
print(td.hour)
print(td.minute)
print(td.second)
print(td.microsecond)

print()

formatted = today.strftime("%B %d, %Y")
print(formatted)

print()

# Fixed format specifier (%d for day 18, %m for month 03)
date = "2004-18-03 12:27:39"
date_obj = dt.strptime(date, "%Y-%d-%m %H:%M:%S")
print(date_obj)

birthday = "2004-18-03 12:27:39"
birthday_obj = dt.strptime(birthday, "%Y-%d-%m %H:%M:%S")

today = dt.now()

age = today.year - birthday_obj.year - ((today.month, today.day) < (birthday_obj.month, birthday_obj.day))

print(f"Birthday: {birthday_obj.strftime('%B %d, %Y')}")
print(f"Current Age: {age} years old")

print()

total_days = (today - birthday_obj).days
print(total_days)






import random
points = 0
while True:
    value = random.randint(1, 6)
    print(value)
    match(value):
        case 1:
            points += 5
        case 2:
            points += 3
        case 3:
            points += 1
        case 4:
            break
        case 5:
            points += 10
        case 6:
            points += 20
print(f"Total points accumulated {points}")


import random

choices = ["rock", "paper", "scissor"]
botScore = userScore = 0

while True:
    if botScore == 3:
        print(f"Computer Wins! Score is {botScore - userScore}")
        break
    elif userScore == 3:
        print(f"You Win! Score is {userScore - botScore}")
        break
    bot = random.choice(choices)
    print("""
    1. Rock
    2. Paper
    3. Scissor
    """)

    user = int(input("Enter your choice: "))
    if user == 1:
        print("You picked rock")
        if bot == "rock":
            print("Bot picked rock")
            print("Tie")
        elif bot == "paper":
            print("Bot picked paper")
            print("Bot wins")
            botScore += 1
        else:
            print("Bot picked scissor")
            print("You win")
            userScore += 1
    elif user == 2:
        print("You picked paper")
        if bot == "rock":
            print("Bot picked rock")
            print("You win")
            userScore += 1
        elif bot == "paper":
            print("Bot picked paper")
            print("Tie")
        else:
            print("Bot picked scissor")
            print("Bot wins")
            botScore += 1
    elif user == 3:
        print("You picked scissor")
        if bot == "rock":
            print("Bot picked rock")
            print("Bot wins")
            botScore += 1
        elif bot == "paper":
            print("Bot picked paper")
            print("You win")
            userScore += 1
        else:
            print("Bot picked scissor")
            print("Tie")
    else:
        print("Invalid choice")


























