student = {
    "name": "Karan",
    "age": 20,
    "grade": "A",
    "city": "Delhi"
}

key_to_remove = input("Enter the key to remove: ")

if key_to_remove in student:
    del student[key_to_remove]
    print("Updated dictionary:", student)
else:
    print("Key not found!")
