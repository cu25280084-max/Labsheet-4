# Q16_sort_dictionary_by_values
students = {"Ram": 85, "Sita": 90, "Mohan": 75}
sorted_items = sorted(students.items(), key=lambda x: x[1])  # sort by value
sorted_dict = {}

for key, value in sorted_items:  # loop through sorted pairs
    sorted_dict[key] = value     # add to new dictionary

print("Dictionary sorted by values:", sorted_dict)
