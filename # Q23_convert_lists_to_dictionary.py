# Q23_convert_lists_to_dictionary
keys = ["Ram", "Sita", "Mohan"]
values = [85, 90, 75]
final = {}

for i in range(len(keys)):          # loop through indexes
    final[keys[i]] = values[i]     # assign value to corresponding key

print("Dictionary created from lists:", final)
