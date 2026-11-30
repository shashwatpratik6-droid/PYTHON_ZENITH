n = int(input())
price = list(map(int,input().split()))

for i in range(0,n):
    if price[i]>100:
        print(price[i],end=" ")

count=0
for i in range(0,n):
    if price[i]<=50:
        count+=1
print(count)
Sum = 0
for i in range(0,n):
    Sum+=price[i]
print(Sum)

if Sum>=1000:
    print(f"{Sum * 0.1:.2f}")