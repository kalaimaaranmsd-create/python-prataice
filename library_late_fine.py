
n = int(input())

total = 0

for i in range(n):
    name, taken, returned = input().split()
    taken = int(taken)
    returned = int(returned)
    if returned < taken:
        print(name + ":", "INVALID")
    else:
        days = returned - taken
        fine = 0
        if days > 14:
            fine = fine + min(days - 14, 7) * 2
        if days > 21:
            fine = fine + (days - 21) * 5
        if fine > 100:
            fine = 100
        total = total + fine
        print(name + ":", days, "days, fine", fine)
print("Collected:", total)
