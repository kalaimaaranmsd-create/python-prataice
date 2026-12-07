
keys = {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz"
}

d = {}

for key in keys:
    letters = keys[key]
    for i in range(len(letters)):
        d[letters[i]] = str(key) * (i + 1)

s = input()

ans = []
total = 0
prev = ""

for i in range(len(s)):
    if s[i] == ' ':
        ans.append("0")
        total = total + 1
        prev = ""
    else:
        value = d[s[i]]
        ans.append(value)
        total = total + len(value)
        if prev != "" and prev == value[0]:
            total = total + 2
        prev = value[0]
print(" ".join(ans))
print(total)
