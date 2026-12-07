
t = int(input())

for x in range(t):

    s = input().strip()
    lst = list(s)
    n = len(lst)
    i = n - 2
    while i >= 0 and lst[i] >= lst[i + 1]:
        i = i - 1
    if i < 0:
        print("NO UPGRADE")
    else:
        j = n - 1
        while lst[j] <= lst[i]:
            j = j - 1
        lst[i], lst[j] = lst[j], lst[i]
        left = i + 1
        right = n - 1
        while left < right:
            lst[left], lst[right] = lst[right], lst[left]
            left = left + 1
            right = right - 1
        ans = "".join(lst)
        difference = int(ans) - int(s)
        print(ans, difference)
