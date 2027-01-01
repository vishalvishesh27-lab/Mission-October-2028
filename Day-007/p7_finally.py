def fun1():
  try:
    l = [1 ,2, 3, 4, 5]
    i = int(input("Enter an index: "))
    print(l[i])
    return 1
  except:
    print("Some errors")
    return 0
    
  finally:
    print("Always excuted")
    
    
x = fun1()
print(x)