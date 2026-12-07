
date = input()

day = int(date[:2])
month = int(date[3:])

months = [31, 28, 31, 30, 31, 30,
          31, 31, 30, 31, 30, 31]

days = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday",
        "Sunday"]

if month < 1 or month > 12:
    print("Invalid Date")
elif day < 1 or day > months[month - 1]:
    print("Invalid Date")
else:
    total = day
    for i in range(month - 1):
        total = total + months[i]
    index = (3 + total - 1) % 7
    weekday = days[index]
    if index == 5 or index == 6:
        print(weekday, "Day", total, "Holiday")
    else:
        print(weekday, "Day", total, "Working")
