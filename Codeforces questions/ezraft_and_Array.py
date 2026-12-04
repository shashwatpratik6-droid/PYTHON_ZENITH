n = int(input())
d = []
for i in range(1,n+1):
    l = []
    x = int(input())
    for j in range(1,x+1):
        l.append(j)
    d.append(l)
for i in d:
    for j in i:
        print(j,end=" ")
    print()