with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
    # сегодняшняя дата -- номер дня в году
    day1, month1 = infile.readline().strip().split(".")
    today = int(day1)
    for m in range(1, int(month1)):
        if m == 2:
            today += 28
        elif m == 4 or m == 6 or m == 9 or m == 11:
            today += 30
        else:
            today += 31

    n = int(infile.readline())

    for i in range(n):
        cell, date = infile.readline().split()
        day2, month2 = date.split(".")
        number = int(day2)
        for m in range(1, int(month2)):
            if m == 2:
                number += 28
            elif m == 4 or m == 6 or m == 9 or m == 11:
                number += 30
            else:
                number += 31
        if today - number > 3:
            outfile.write(cell + "\n")