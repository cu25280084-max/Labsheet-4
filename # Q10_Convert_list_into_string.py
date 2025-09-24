# Q10_list_to_string
lst = input("Enter a list: ").split()  # split input into list of strings
result = ""

# iterate through list and add elements to string
for item in lst:
    result += str(item)  # Q10_concat_each_item

print("Converted String:", result)
