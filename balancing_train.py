
n = int(input())
lst = list(map(int, input().split()))

total = sum(lst)

if total % n != 0:
    print(-1)
else:
    avg = total // n
    balance = 0
    moves = 0
    for i in range(n):
        balance = balance + lst[i] - avg
        moves = moves + abs(balance)
    print(moves)
