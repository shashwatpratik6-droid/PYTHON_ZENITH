n = int(input())
num = list(map(int,input().split()))
Sum = 0
greater = []
count=0
for i in range(n):
    Sum+=num[i]
    if num[i]>100:
        greater.append(num[i])
    else:
        continue
    if num[i]<=50:
        count+=1
    else:
        continue
for j in range(len(greater)):
    print(greater[j],end=" ")
print()
print(count)
print(Sum)
if Sum>1000:
    value = Sum-(0.1*Sum)
    print(f"{value:.2f}")
else:
    print(f"{Sum:.2f}")