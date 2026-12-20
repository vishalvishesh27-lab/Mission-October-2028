def calculategmean(a, b):
    gmean = (a*b)/(a/b)
    print(gmean)

def isGreater(a, b):
    if (a>b):
        print("a is greater than b")
    else:
        print("b is greater than a")

a = 15
b = 20

calculategmean(a, b)
isGreater(a, b)