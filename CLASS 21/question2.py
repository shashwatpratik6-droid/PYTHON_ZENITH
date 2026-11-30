n = int(input())
for i in range(1,n+1,2):
    if n%2==0 and i==n-1:
        print(i,end="")
    elif n%2!=0 and i==n:
        print(i,end="")
    else:
        print(i,end=" ")
