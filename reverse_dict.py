data = {"a": 1, "b": 2, "c": 3}

reversed_dict = {value: key for key, value in data.items()}

print("Original:", data)
print("Reversed:", reversed_dict)
