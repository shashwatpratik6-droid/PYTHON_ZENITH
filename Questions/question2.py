n = int(input())
num = list(map(int,input().split()))
Sum = 0
greater = []
count = 0
for i in range(n):
    Sum+=num[i]
    if num[i]>100:
        greater.append(num[i])
    if num[i]<=50:
        count+=1
    else:
        continue
if len(greater)>0:
    for i in range(len(greater)):
        if i!=len(greater):
            print(greater[i],end=" ")
        else:
            print(greater[i])
    print()
else:
    print(None)
print(count)
print(Sum)
if Sum>1000:
    value = Sum-(Sum*0.1)
    print(f"{value:.2f}")
else:
    print(f"{Sum:.2f}")



# note we should always use the continue function at the last of the loop so that it does not overwriter the codes written bellow