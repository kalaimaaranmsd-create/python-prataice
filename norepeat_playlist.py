
n = int(input())
lst = input().split()

d = {}

left = 0
max_len = 0
ans = []

for right in range(n):
    word = lst[right].lower()
    if word in d and d[word] >= left:
        left = d[word] + 1
    d[word] = right
    length = right - left + 1
    if length > max_len:
        max_len = length
        ans = lst[left:right + 1]
print(max_len)
print(*ans)
