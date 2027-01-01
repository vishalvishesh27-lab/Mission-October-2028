a = input("Enter the number: ")
print(f"Multiplication table of {a} is:")
try:
    for i in range(1, 11):
        print(f"{a} x {i} = {int(a) * i}")
except:
    print("Invalid")
print("A")
print("B")


try:
    num =int(input("Enter an integer: "))
    a=[10,20]
    print(a[num])
except ValueError:
    print("Invalid input! Please enter a valid integer.")
    
except IndexError:
    print("index error")    
