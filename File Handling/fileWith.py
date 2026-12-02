with open("notes.txt") as f:
    whole = f.read()
    print(whole)


with open("notes.txt") as f:
    whole = f.readlines()
    print(whole)



with open("notes.txt") as f:
    for line in f:
        print(line)