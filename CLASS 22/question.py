l = [2,9,4,8,7,11,6,-1,-2,-3,-7,-11,-4]
ev=[]
odd=[]
for i in range(len(l)):
    if l[i]%2==0:
        ev.append(l[i])
    else:
        odd.append(l[i])
x = sorted(ev)+sorted(odd,reverse=True)
for i in range(len(l)):
    l[i]=x[i]
print(l)