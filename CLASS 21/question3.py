rows = int(input())
colums = int(input())
num = 1
matrix=[]
for i in range(1,rows+1):
    for j in range(1,colums+1):
        if j >1:
            print(" ",end="")
        print(num,end="")
        num +=1
    print()
