#LA1

scores = []

while True:
    input_score = input("Enter score (-1 to stop): ")
    try:
        score = float(input_score)
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if score == -1:
        break

    if score.is_integer():
        scores.append(int(score))
    else:
        scores.append(score)


if len(scores) > 0:
    print("Scores Entered")
    for index in range(len(scores)):
        print(f"{index}. {scores[index]}")


if len(scores) > 0:
    highest = max(scores)
    lowest = min(scores)

    average = sum(scores)/len(scores)
    round_avr = round(average, 2)

    print(f"Highest Score: {highest}")
    print(f"Lowest Score: {lowest}")
    print(f"Average (rounded): {round_avr}")
else:
    print("There are no scores")


    
