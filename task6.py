try:
    with open("input.txt", "r") as infile:
        lines = infile.readlines()
    n = int(lines[0])
    if len(lines) - 1 == n:
        result = "YES"
    else:
        result = "NO"
except ValueError:
    result = "ERROR"

with open("output.txt", "w") as outfile:
    outfile.write(result)