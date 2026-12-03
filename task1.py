with open("input.txt", "r") as infile:
    text = infile.read()

with open("output.txt", "w") as outfile:
    outfile.write(text.upper())