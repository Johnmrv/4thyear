scores = []

def addScores():
    while True:
        try:
            score = float(input("Enter score 0-100 (-1 to stop): "))
            if score == -1:
                break

            if score < 0 or score > 100:
                print("Enter a number from 0 - 100 only.")
                continue

            if score.is_integer():
                scores.append(int(score))
            else:
                scores.append(score)

        except ValueError:
            print("Invalid input. Enter a number only.")

            
def displayScores():
    if len(scores) == 0:
        print("There are no scores.")
        return

    print("====== All Scores ======")
    for ind in range(len(scores)):
        print(f"{ind + 1}. {scores[ind]}")

    highest = max(scores)
    lowest = min(scores)
    mean = sum(scores) / len(scores)
    round_mean  = round(mean, 2)
    sorted_scores = sorted(scores)
    n = len(sorted_scores)

    if n % 2 == 1:
        median = sorted_scores[n // 2]
    else:
        median = (sorted_scores[n // 2 - 1] + sorted_scores[n // 2]) / 2

    median = round(median, 2)

    highestCount = max(scores, key=scores.count)
    count = scores.count(highestCount)

    if count == 1:
        mode = "No mode"
    else:
        mode = []
        for score in scores:
            if scores.count(score) == count and score not in mode:
                mode.append(score)
    print("====== Score Result ======")
    print(f"Highest Score: {highest}")
    print(f"Lowest Score: {lowest}")
    print(f"Mean: {round_mean}")
    print(f"Median: {median}")
    print(f"Mode: {mode}")

def searchReplace():
    if len(scores) == 0:
        print("There are no scores to search")
        return
    
    try:
        oldScore = float(input("Enter score to search: "))

        if oldScore not in scores:
            print("Score non found.")
            return

        newScore = float(input("Enter replacement score (0-100): "))

        if newScore < 0 or newScore > 100:
            print("Enter a score from 0-100 only.")
            return

        if newScore.is_integer():
            newScore = int(newScore)

        for index in range(len(scores)):
            if scores[index] == oldScore:
                scores[index] = newScore

        print("Score replaced successfully.")

    except ValueError:
        print("Invalid input. Enter a number only.")

def removeDuplicates():
    if len(scores) == 0:
        print("There are no socres.")
        return

    uniqueScores = []

    for score in scores:
        if score not in uniqueScores:
            uniqueScores.append(score)
    print("Original Scores: ", scores)
    print("Scores without duplicates: ", uniqueScores)

def sortScores():
    if len(scores) == 0:
        print("There are no scores to sort")
        return


    ascending = sorted(scores)
    descending = sorted(scores, reverse = True)


    print(f"Ascending: {ascending}")
    print(f"Descending: {descending}")
        
        
    

while True:
    print("====== Student Score System ======")
    print("[1] Add Scores ")
    print("[2] Display Scores")
    print("[3] Search and Replace")
    print("[4] Remove Duplicate")
    print("[5] Sort Scores")
    print("[6] Exit Program")

    choice = input("Enter you choice: ")

    match choice:
        case "1":
            addScores()
        case "2":
            displayScores()
        case "3":
            searchReplace()
        case "4":
            removeDuplicates()
        case "5":
            sortScores()
        case "6":
            print("Program exited.")
            break
        case _:
            print("Invalid choice, Please select 1-6.")









            
        
