students = {
    "Amit": 85,
    "Riya": 92,
    "Karan": 78,
    "Simran": 95,
    "John": 88
}

topper = max(students, key=students.get)

print("Topper:", topper, "with marks", students[topper])