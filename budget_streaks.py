
n, b = map(int, input().split())
lst = list(map(int, input().split()))

d = {0: [1, 0]}

total = 0
count = 0
longest = 0

for i in range(n):
    total = total + lst[i]
    find = total - b
    if find in d:
        count = count + d[find][0]
        length = i + 1 - d[find][1]
        if length > longest:
            longest = length
    if total not in d:
        d[total] = [0, i + 1]
    d[total][0] = d[total][0] + 1
if count == 0:
    print("NO STREAK")
else:
    print(count, longest)
