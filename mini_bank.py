
n = int(input())

d = {}

for i in range(n):

    data = input().split()

    if data[0] == "OPEN":

        name = data[1]
        amount = int(data[2])

        if name in d or amount < 500:
            print(name, "CANNOT OPEN")

        else:
            d[name] = amount
            print(name, "OPENED", amount)

    elif data[0] == "DEPOSIT":

        name = data[1]
        amount = int(data[2])

        if name not in d:
            print(name, "NO ACCOUNT")

        else:
            d[name] = d[name] + amount
            print(name, "BALANCE", d[name])

    elif data[0] == "WITHDRAW":

        name = data[1]
        amount = int(data[2])

        if name not in d:
            print(name, "NO ACCOUNT")
        elif d[name] - amount < 500:
            print(name, "INSUFFICIENT")
        else:
            d[name] = d[name] - amount
            print(name, "BALANCE", d[name])
    elif data[0] == "TRANSFER":
        sender = data[1]
        receiver = data[2]
        amount = int(data[3])
        if sender not in d:
            print(sender, "NO ACCOUNT")
        elif receiver not in d:
            print(receiver, "NO ACCOUNT")
        elif d[sender] - amount < 500:
            print(sender, "INSUFFICIENT")
        else:
            d[sender] = d[sender] - amount
            d[receiver] = d[receiver] + amount
            print(sender, "SENT", amount, "TO", receiver)
print()
for name in sorted(d):
    print(name, d[name])
