
lst = input().split()

total = 0
runs = 0
wickets = 0
balls = 0
over = 1

for i in range(len(lst)):
    if lst[i] == "Wd" or lst[i] == "Nb":
        runs = runs + 1
        total = total + 1
    elif lst[i] == "W":
        wickets = wickets + 1
        balls = balls + 1
    else:
        value = int(lst[i])
        runs = runs + value
        total = total + value
        balls = balls + 1
    if balls == 6:
        print("Over", str(over) + ":", runs,
              "runs, Score", str(total) + "/" + str(wickets))
        over = over + 1
        runs = 0
        balls = 0
if balls > 0:
    print("Over", over, "(" + str(balls), "balls):",
          runs, "runs, Score", str(total) + "/" + str(wickets))
