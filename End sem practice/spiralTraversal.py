# r,c = map(int,input().split())
# matrix = []
# for i in range(r):
#     matrix.append(list(map(int,input().split())))
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]
r = len(matrix)-1
c = len(matrix[0])-1


for i in range(r):
    print(matrix[0][i],end=" ")
for j in range(c+1):
    print(matrix[j][c],end=" ")
for i in range(c-1,-1,-1):
    print(matrix[r][i],end=" ")
for j in range(r,1,-1):
    print(matrix[j-1][0],end=" ")