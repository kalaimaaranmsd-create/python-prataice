
n = int(input())

d = {}

collected = 0

for i in range(n):
    action, car, time = input().split()
    hour, minute = map(int, time.split(":"))
    current = hour * 60 + minute
    if action == "IN":
        if car in d:
            print(car, "ALREADY INSIDE")
        else:
            d[car] = current
    else:
        if car not in d:
            print(car, "NOT FOUND")
        else:
            entry = d[car]
            stay = current - entry
            hours = (stay + 59) // 60
            fee = 20 + (hours - 1) * 10
            collected = collected + fee
            print(car, "paid", fee, "for", stay, "min")
            del d[car]
print("Still inside:", len(d))
print("Collected:", collected)
