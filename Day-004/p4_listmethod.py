l=[1,2,3,4]
print(l)
l.append(7)
print(l)
#add seven in last using append
l.reverse()
print(3)

print(l.index(4))
#1 no. par jo hoga wahi show hoga

m=l.copy()
m[0]
print(l)
#jo bhi l ma rakhoga wahi hoga
l.insert(1,899)
print(l)
# matlab 1 ka jagha par 899 hoga
m=[90,100,110]
l.extend(m)
print(l)

k=l+m
print(k)