# Q8_pairs_with_given_sum
nums = list(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter the target number: "))

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):  # check only next elements to avoid repeats
        if nums[i] + nums[j] == target:  # check if sum equals target
            print("Sum of these numbers is equal to target number: ", "(", nums[i], ",", nums[j], ")")
