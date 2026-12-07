
s = input()

unique = len(set(s))

d = {}

left = 0
count = 0

min_len = len(s) + 1
start = 0

for right in range(len(s)):
    ch = s[right]
    if ch not in d:
        d[ch] = 0
    d[ch] = d[ch] + 1
    if d[ch] == 1:
        count = count + 1
    while count == unique:
        length = right - left + 1
        if length < min_len:
            min_len = length
            start = left
        d[s[left]] = d[s[left]] - 1
        if d[s[left]] == 0:
            count = count - 1
        left = left + 1
ans = s[start:start + min_len]
print(min_len, start + 1)
print(ans)
