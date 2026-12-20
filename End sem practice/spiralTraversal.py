# r,c = map(int,input().split())
# matrix = []
# for i in range(r):
#     matrix.append(list(map(int,input().split())))
# r-=1
# c-=1





# r = len(matrix)-1
# c = len(matrix[0])-1
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]


top = 0
left = 0
bottom = len(matrix)-1
right = len(matrix[0])-1
while top<=bottom and left<=right:
    for i in range(left,right):
        print(matrix[top][i],end=" ")
    for j in range(top,bottom+1):
        print(matrix[j][bottom],end=" ")
    for i in range(right-1,left,-1):
        print(matrix[right][i],end=" ")
    for j in range(bottom,top,-1):
        print(matrix[j][top],end=" ")
    top+=1
    left+=1
    bottom-=1
    right-=1