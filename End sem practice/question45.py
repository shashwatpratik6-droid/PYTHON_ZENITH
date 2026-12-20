r, c = map(int, input().split())
matrix = []
for i in range(r):
    matrix.append(list(map(int, input().split())))

r1, c1 = map(int, input().split())
matrix1 = []
for i in range(r1):
    matrix1.append(list(map(int, input().split())))

if c == r1:
    for i in range(r):              
        row = []
        for j in range(c1):         
            total = 0
            for k in range(c):      
                total += matrix[i][k] * matrix1[k][j]
            row.append(total)
        print(*row)
else:
    print("Not Possible")