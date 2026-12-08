rows = int(input())
colums = int(input())

matrix = []
num = 0
for i in range(1,rows+1):
    row = []
    for j in range(1,colums+1):
        num+=1
        row.append(num)
    matrix.append(row)

for i in range(rows):
    for j in range(colums):
        print(matrix[i][j],end=" ")
    print()