try:
    with open("input.txt", "r") as infile:
        a = int(infile.readline())
        b = int(infile.readline())
        c = int(infile.readline())
    result = a / b + c
except ValueError:
    result = "data error"
except ZeroDivisionError:
    result = "division by 0"

with open("output.txt", "w") as outfile:
    outfile.write(str(result))