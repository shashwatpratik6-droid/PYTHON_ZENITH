r,c = map(int,input().split())
matrix = []
i=0
while i <r:
    rows = list(map(int,input().split()))
    matrix.append(rows)
    i+=1

for i in range(r):
    for j in range(c):
        for k in range(r+1):
            if i+j==k:
                print(matrix[i][j],end=" ")
        print()
                                                                                                                                        