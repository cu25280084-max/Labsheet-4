# Q27_remove_duplicate_values
students = {"Ram": 85, "Sita": 90, "Mohan": 85, "Geeta": 90}
unique_dict = {}
seen_values = set()  # keep track of values already added

for key, value in students.items():  # loop through key-value pairs
    if value not in seen_values:     # if value not seen before
        unique_dict[key] = value     # add to new dictionary
        seen_values.add(value)       # mark value as seen

print("Dictionary after removing duplicate values:", unique_dict)
