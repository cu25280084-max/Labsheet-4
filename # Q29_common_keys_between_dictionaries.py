# Q29_common_keys_between_dictionaries
dict1 = {"Ram": 85, "Sita": 90, "Mohan": 75}
dict2 = {"Sita": 95, "Mohan": 80, "Geeta": 88}
common_keys = []

for key in dict1.keys():          # loop through keys of first dictionary
    if key in dict2:              # check if key exists in second dictionary
        common_keys.append(key)   # add to list of common keys

print("Common keys:", common_keys)
