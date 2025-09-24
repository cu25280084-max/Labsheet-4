# Q15_sort_dictionary_by_keys
students = {"Ram": 15, "Sita": 90, "Mohan": 95}

sorted_students = {}  
for key in sorted(students.keys()):  # loop through sorted keys
    sorted_students[key] = students[key]  # add key-value in sorted order

print("Dictionary sorted by keys:", sorted_students)
