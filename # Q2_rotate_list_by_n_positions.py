# Q2_rotate_list_by_n_positions
nums = list(map(int, input("Enter numbers separated by space: ").split()))  # input list
n = int(input("For how many positions you want to rotate your list: "))  # input rotation count
list1 = nums[-n:]  # last n elements for rotation
list2 = nums[:-n]  # remaining elements
final = list1 + list2  # combine for rotated list
print("Rotated list is: ", final)
