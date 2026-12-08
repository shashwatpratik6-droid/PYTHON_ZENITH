n = int(input())
num = list(map(int, input().split()))
Sum = 0
greater = []
count = 0

for i in range(n):
    Sum += num[i]

    if num[i] > 100:
        greater.append(num[i])

    if num[i] <= 50:
        count += 1

if len(greater) == 0:
    print("None")
else:
    print(*greater)

print(count)
print(Sum)

if Sum > 1000:
    value = Sum - (0.1 * Sum)
    print(f"{value:.2f}")
else:
    print(f"{Sum:.2f}")