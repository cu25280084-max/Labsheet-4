# Q22_number_square_dictionary
n = int(input("Enter the number up to which you want squares: "))
final = {}

for i in range(n+1):             # loop from 0 to n-1
    final[i] = i**2            # add key-value pair (number: square)

print("Dictionary with numbers as keys and their squares as values:")
print(final)
