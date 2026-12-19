r,c = map(int,input().split())
matrix = []
i=0
while i <r:
    rows = list(map(int,input().split()))
    matrix.append(rows)
    i+=1
newMatrix = []
a = 0
while a<c:
    k=0
    total=0
    while k<r:
        if matrix[k][a]<=4:
            matrix[k][a]=0
        k+=1
    d=0
    while d<r:
        total+=matrix[d][a]
        d+=1
    newMatrix.append(total)
    a+=1


n = 0
while n<len(newMatrix):
    print(newMatrix[n],end=" ")
    n+=1

    
        