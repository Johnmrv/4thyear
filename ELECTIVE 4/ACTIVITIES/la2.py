scores = []

print("====== Student Grade System ======")
while True:
    try:
        int_score = input("Enter score 0-100 only: ")
        raw_score  = float(int_score)

        if raw_score == -1:
            break
        
        if raw_score < 0 or raw_score > 100:
            print("Error, enter score from 0-100 only")
    except ValueError:
        print("Enter a number only.")
        continue

    

    if raw_score.is_integer():
        scores.append(int(raw_score))
    else:
        scores.append(raw_score)
    

if len(scores) > 0:
    print("===== All Scores =====")
    for elem in range(len(scores)):
        print(f"{elem}. {scores[elem]}")
    highest = max(scores)
    lowest = min(scores)
    mean  = sum(scores) / len(scores)
    round_mean = round(mean, 2)
    sort_scores = sorted(scores)
    n = len(sort_scores)

    if n % 2 == 1:
        median = sort_scores[n//2]
    else:
        midean = (sort_score[n // 2 -1] + sort_score[n // 2]) / 2

    round_median = round(median, 2)

    mode_count = max(scores, key=scores.count)
    count = scores.count(mode_count)

    if count == 1:
        mode = "No mode"
    else:
        mode = []
        for score in scores:
            if score.count(score) == count and score not in mode:
                mode.append(score)

    print(f"====== Grade Result ======")
    print(f"Highet Score")

    
        















    
    
        
        
    
