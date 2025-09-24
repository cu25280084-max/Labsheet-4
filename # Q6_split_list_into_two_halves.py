# Q6_split_list_into_two_halves
nums = list(map(int, input("Enter numbers separated by space: ").split()))  
length = len(nums)
h = int(length / 2)  
first_half = nums[:h]  # first half
Second_half = nums[h:]  # second half
print("First half of the list is: ", first_half)
print("Second half of the list is: ", Second_half)
