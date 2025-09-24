# Q4_product_of_list_elements
nums = list(map(int, input("Enter numbers separated by space: ").split()))
total = 1  # initialize with 1 for multiplication
for i in nums:  # multiply each element
    total *= i
print("Product of numbers in the list is: ", total)
