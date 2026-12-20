tup=(1,5,4,6)
print(type(tup))
#agar 1 element ka tupel bana kar rakhoga tab nahi raun hoaga py confuse ho jayga tum ko 1 element ka baad , laga ahe padaga
print(type(tup),tup)
print(len(tup))
# it do not change like list ex tup[0]=90
print(tup[0])
print(tup[1])
print(tup[2])

#check no. in tup or not
if 6 in tup:
    print("Yes")
    
    tup2 = tup[1:4]
    print(tup)