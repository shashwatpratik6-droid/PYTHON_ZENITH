r,c = map(int,input().split())
matrix = []
i=0
while i <r:
    rows = list(map(int,input().split()))
    matrix.append(rows)
    i+=1
for num in range(r+c-1):
    diagonal =[]
    for i in range(r):
        for j in range(c):
            if i+j == num:
                diagonal.append(matrix[i][j])
    print(*diagonal)
        
        
                                                                                                                                        