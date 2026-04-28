students = [("Ali", 85), ("Dina", 92), ("Mira", 78)]
students_sorted = sorted(students, key=lambda x: x[1], reverse=True)
print(students_sorted)