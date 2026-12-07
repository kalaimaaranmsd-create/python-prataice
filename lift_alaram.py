
capacity = int(input())
n = int(input())

weights = list(map(int, input().split()))

total = 0
count = 0

for i in range(n):
    if total + weights[i] <= capacity:
        total = total + weights[i]
        count = count + 1
    else:
        break
waiting = n - count
if waiting == 0:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", waiting)
