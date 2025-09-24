# Q3_remove_negative_numbers
nums = list(map(int, input("Enter numbers separated by space: ").split()))
new = []  
for i in nums:  
    if i >= 0:  # keep only non-negative numbers
        new.append(i)  
print("positive number in the list are: ", new)
