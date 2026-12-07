
p = int(input())
n = int(input())

words = input().split()

d = {}

prev = ""
longest = ""
lost = False

for i in range(n):
    word = words[i]
    w = word.lower()
    player = (i % p) + 1
    if len(word) < 3:
        print("Player", player, "loses at turn",
              i + 1, ": TOO SHORT")
        lost = True
        break
    elif i > 0 and w[0] != prev[-1]:
        print("Player", player, "loses at turn",
              i + 1, ": WRONG START")
        lost = True
        break
    elif w in d:
        print("Player", player, "loses at turn",
              i + 1, ": REPEATED")
        lost = True
        break
    else:
        d[w] = 1
        prev = w
        if len(word) > len(longest):
            longest = word
if lost == False:
    print("No one lost. Longest word:", longest)
