r,c = map(int,input().split())
matrix = []
i=0
while i <r:
    rows = list(map(int,input().split()))
    matrix.append(rows)
    i+=1


diagonal = []
for num in range(r+c-1):
    total=0
    for i in range(r):
        for j in range(c):
            if i+j == num:
                total+=matrix[i][j]               
    num+=1
    diagonal.append(total)
print(*diagonal)
# for num in diagonal:
#     print(num,end="")

