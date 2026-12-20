marks =[4,5,6,"hello",4,8,9,0,1]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[3])

if 6 in marks:
    print("yes")
else:
    print("no")
if "he" in "hello":
    print("yes")
    
    print (marks)
    print(marks[1:3])
    print(marks[1:8:3])
#compherehension list
list=[ i*i for i in range(10)]
print(list)
    