nums = {1, 2, 3, 3, 4}
print("Set:", nums)          # {1, 2, 3, 4}
print("Length:", len(nums))    # 4
print("2 in nums:", 2 in nums) # True

# Empty set banane ke liye set() use karein ({} se empty dict banti hai)
empty_set = set()
print("Type of empty_set:", type(empty_set))  # <class 'set'>

# List se set banana
fruits = set(["apple", "banana", "apple"])
print("Fruits set:", fruits)