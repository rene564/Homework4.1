with open("input.txt", "r") as infile:
    lines = infile.readlines()

with open("output.txt", "w") as outfile:
    for line in lines:
        if line[0] == "A" or line[0] == "a":
            outfile.write(line)
