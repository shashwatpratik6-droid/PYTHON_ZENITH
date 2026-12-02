with open("notes.txt") as f:
    whole = f.read()
    print(whole)


with open("notes.txt") as f:
    whole = f.readlines()
    print(whole)



with open("notes.txt") as f:   #in these three ways we use this method to read file because it take less memory to perform task in the file.
    for line in f:
        print(line)
        