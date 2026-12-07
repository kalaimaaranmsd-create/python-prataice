
r, s = map(int, input().split())

n = int(input())

seats = []

for i in range(r):
    row = ['.'] * s
    seats.append(row)

for i in range(n):
    data = input().split()
    if data[0] == "BOOK":
        row = ord(data[1]) - ord('A')
        seat = int(data[2]) - 1
        count = int(data[3])
        if row < 0 or row >= r or seat < 0 or seat + count > s:
            print("FAILED")
        else:
            free = True
            for j in range(seat, seat + count):
                if seats[row][j] == 'X':
                    free = False
                    break
            if free:
                for j in range(seat, seat + count):
                    seats[row][j] = 'X'
                print("BOOKED", data[1] + str(seat + 1),
                      "to", data[1] + str(seat + count))
            else:
                print("FAILED")
    elif data[0] == "BEST":
        count = int(data[1])
        found = False
        for row in range(r):
            for seat in range(s - count + 1):
                free = True
                for j in range(seat, seat + count):
                    if seats[row][j] == 'X':
                        free = False
                        break
                if free:
                    for j in range(seat, seat + count):
                        seats[row][j] = 'X'
                    row_name = chr(65 + row)
                    print("BEST", row_name + str(seat + 1),
                          "to", row_name + str(seat + count))
                    found = True
                    break
            if found:
                break
        if found == False:
            print("HOUSEFULL")
for i in range(r):
    print(chr(65 + i), "".join(seats[i]))
