word = ""
with open("input.txt", "r") as infile:
    lines = infile.readlines()

for line in lines:
    line = line.strip()
    if line != "":
        word += line[0]

with open("output.txt", "w") as outfile:
    outfile.write(word)