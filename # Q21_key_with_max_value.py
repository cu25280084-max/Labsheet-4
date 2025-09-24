# Q21_key_with_max_value
students = {"Ram": 80, "Sita": 90, "Mohan": 75}

maximum = 0
max_key = ""  

for key, value in students.items():  # loop through key-value pairs
    if value > maximum:               # check if value is greater than current maximum
        maximum = value               # update maximum value
        max_key = key                 # store the key

print("Key with maximum value:", max_key,",",maximum)

