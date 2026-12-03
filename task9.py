import os

if not os.path.isdir("simple"):
    os.mkdir("simple")

with open("input.txt", "r") as infile:
    lines = infile.readlines()

with open("simple/output.txt", "w") as outfile:
    for i in range(1, len(lines), 2):
        outfile.write(lines[i])