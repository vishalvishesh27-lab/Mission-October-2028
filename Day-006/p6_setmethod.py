a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Elements add aur remove karna
a.add(10)
print("After add(10):", a)

a.discard(99)  # Error nahi deta agar element na ho
a.remove(10)   # Element na ho toh KeyError deta hai
print("After remove(10):", a)

popped = a.pop()  # Kisi ek random element ko nikalta hai
print("Popped:", popped, "| Remaining a:", a)

# Set operations
print("Union (a | b):", a.union(b))
print("Intersection (a & b):", a.intersection(b))
print("Difference (a - b):", a.difference(b))
print("Symmetric Diff (a ^ b):", a.symmetric_difference(b))

# Subset / Superset check
print("{4, 5} subset of b?:", {4, 5}.issubset(b))
print("b superset of {4, 5}?:", b.issuperset({4, 5}))