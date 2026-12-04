l = [-6,9,-7,11,2,-23]

b=[]
for i in range(0,len(l)):
    e = abs(l[i])
    b.append(e)
    l[i]=b[i]

sortl = sorted(l)
print(sortl)