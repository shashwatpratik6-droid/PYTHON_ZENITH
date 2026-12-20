x = int(input())
prices  = list(map(int,input().split()))
greater = []
less =[]
s = 0
for num in prices:
    if num>100:
        greater.append(num)
    if num<=50:
        less.append(num)
    s+=num
print(*greater)
print(len(less))
print(s)
if s>1000:
    su = s-(0.1*s)
    print(f"{su:.2f}")
else:
    print(f"{s:.2f}")

# agar second greatest find karna hai to hum pehle ek list me se greatest find karke remove kar denge uske baad phir se greatest find kar denge jise hume second greatest mil jayega