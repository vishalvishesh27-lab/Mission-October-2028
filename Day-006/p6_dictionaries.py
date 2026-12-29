# Dictionary banana
student = {
    "name": "Aarav",
    "age": 20,
    "course": "B.Tech"
}

print("Student:", student)
print("Name:", student["name"])  # Key se value access karna

# Nayi key add karna aur existing value update karna
student["age"] = 21
student["city"] = "Bhopal"
print("Updated student:", student)

# Key exist karti hai ya nahi
print("course in student:", "course" in student)

# Loop over dictionary
for key, value in student.items():
    print(f"{key} -> {value}")