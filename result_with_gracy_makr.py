
n = int(input())

topper = ""
max_total = -1

for i in range(n):

    data = input().split()
    name = data[0]
    marks = list(map(int, data[1:]))
    fail = 0
    index = -1
    for j in range(5):
        if marks[j] < 35:
            fail = fail + 1
            index = j
    grace = False
    if fail == 1 and marks[index] >= 30:
        marks[index] = 35
        grace = True
    total = sum(marks)
    if fail == 0 or grace == True:
        if grace == True:
            print(name + ":", "Total", total, "PASS (Grace)")
        else:
            print(name + ":", "Total", total, "PASS")
        if total > max_total:
            max_total = total
            topper = name
    else:
        print(name + ":", "Total", total, "FAIL")
if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)
