
n = int(input())
lst = list(map(int, input().split()))

d = {}
proxy = 0

for i in range(len(lst)):
    if lst[i] < 1 or lst[i] > n:
        proxy = proxy + 1
    elif lst[i] in d:
        proxy = proxy + 1
    else:
        d[lst[i]] = 1
absent = []
for i in range(1, n + 1):
    if i not in d:
        absent.append(i)
if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)
print("Proxy:", proxy)
