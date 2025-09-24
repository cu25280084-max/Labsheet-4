# Q19_check_key_exists
students = {"Ram": 85, "Sita": 90, "Mohan": 75}

key_to_check = input("Enter the key to check: ")

if key_to_check in students:  # check if key exists
    print(key_to_check, "exists in the dictionary")
else:
    print(key_to_check, "does not exist in the dictionary")
