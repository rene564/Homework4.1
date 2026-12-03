with open("input.txt", "r") as infile:
    lines=infile.readlines()
with open("output.txt","w") as outfile:
    for line in lines:
        if len(line.strip())>20:
            outfile.write(line)