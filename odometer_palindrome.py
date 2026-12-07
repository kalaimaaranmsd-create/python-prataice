
t = int(input())

for i in range(t):
    s = input().strip()
    num = int(s)
    if num == 999999:
        print("000000 1")
    else:
        half = int(s[:3])
        while True:
            first = str(half).zfill(3)
            rev = ""
            for j in range(2, -1, -1):
                rev = rev + first[j]
            ans = first + rev
            if int(ans) > num:
                break
            half = half + 1
        distance = int(ans) - num
        print(ans, distance)
