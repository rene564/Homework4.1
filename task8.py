with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
    for month in range(1, 13):
        if month == 2:
            days = 28
        elif month == 4 or month == 6 or month == 9 or month == 11:
            days = 30
        else:
            days = 31

        total = 0
        for i in range(days):
            total += int(infile.readline())

        outfile.write(str(total / days) + "\n")