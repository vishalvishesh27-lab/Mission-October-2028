user = {"username": "riya_k", "role": "editor", "active": True}

# .get() safe access deta hai (key na ho toh None ya default value return karta hai)
print("Role:", user.get("role"))
print("Email:", user.get("email", "Not provided"))

# Keys, values, items
print("Keys:", list(user.keys()))
print("Values:", list(user.values()))
print("Items:", list(user.items()))

# .update() se merge ya update karna
user.update({"role": "admin", "country": "India"})
print("After update:", user)

# .pop() se key hatakar value lena
removed_active = user.pop("active")
print("Removed active:", removed_active, "| User:", user)

# .setdefault() sirf tab add karta hai jab key pehle se na ho
user.setdefault("country", "USA")  # Country already "India" hai, badlega nahi
user.setdefault("theme", "dark")    # Nayi key add hogi
print("After setdefault:", user)