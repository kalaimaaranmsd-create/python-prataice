
lst = input().split()

menu = {
    'T': ['Tea', 10],
    'C': ['Coffee', 15],
    'S': ['Samosa', 12],
    'V': ['Vada', 8],
    'P': ['Puff', 20]
}

d = {
    'T': 0,
    'C': 0,
    'S': 0,
    'V': 0,
    'P': 0
}

invalid = 0
total = 0

for i in range(len(lst)):
    ch = lst[i].upper()
    if ch in menu:
        d[ch] = d[ch] + 1
    else:
        invalid = invalid + 1
for ch in menu:
    if d[ch] > 0:
        name = menu[ch][0]
        price = menu[ch][1]
        amount = d[ch] * price
        total = total + amount
        print(name, "x", d[ch], "=", amount)
print("Invalid codes:", invalid)
print("Total:", total)
