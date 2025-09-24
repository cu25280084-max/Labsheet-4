# Q14_merge_two_dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

for key in dict2:           # loop through second dictionary
    dict1[key] = dict2[key] # add key-value to first dictionary

print("Merged dictionary:", dict1)
