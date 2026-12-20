r, c = map(int,input().split())
matrix = []
for i in range(r):
    matrix.append(list(map(int, input().split())))
diagonal = []
for num in range(r + c - 1):
    for i in range(r):
        for j in range(c):
            if i + j == num:
                diagonal.append(matrix[i][j])
    
    
if num % 2 == 0:
    diagonal.reverse()
    
print(*diagonal, end=" ")