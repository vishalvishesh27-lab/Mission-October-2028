# Example 1: for...else (number search)
numbers = [10, 25, 30, 45]
target = 99

for n in numbers:
    if n == target:
        print(f"Found {target}!")
        break
else:
    # Ye tab chalega jab loop poora chal gaya aur break nahi hua
    print(f"{target} list mein nahi mila.")

# Example 2: for...else jab break ho jaye
for n in numbers:
    if n == 30:
        print("30 mil gaya, loop break!")
        break
else:
    print("Ye print nahi hoga kyunki break chala tha.")

# Example 3: while...else
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1
else:
    print("Countdown complete (break nahi hua).")