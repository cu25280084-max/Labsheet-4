# Q9_Flatten a nested list
nested = [1, 2, [3, 4], 5, [6, 7]]
new = []
for x in nested:
    if type(x) == list:       # check if element is a list
        new.extend(x)         # add elements of sub-list
    else:
        new.append(x)         # add single element
print("Flattened list is: ", new)
