# Q1_sum_and_average_of_list
nums = list(map(int, input("Enter numbers separated by space: ").split()))  # input list
Total = 0  # initialize sum
length = len(nums)  # number of elements
for i in nums:  # loop through list
    Total += i  # add to sum
print("Sum of each element in the list is: ", Total)  # print sum
print("Average of each element in the list is: ", Total / length)  # print average
