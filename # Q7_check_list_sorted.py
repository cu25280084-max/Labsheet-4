# Q7_check_list_sorted
nums = list(map(int, input("Enter numbers separated by space: ").split()))
copy_of_input = nums.copy()  
nums.sort()  # sort the list in place
if copy_of_input == nums:  # compare original with sorted
    print("List is already sorted")
else:
    print("List is not sorted")
