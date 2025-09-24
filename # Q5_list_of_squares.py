# Q5_list_of_squares
n = int(input("Enter for how many number you want squares: "))
output = []
for i in range(1, n + 1):  
    squ = i ** 2  # square the number
    output.append(squ)  
print("list of square for n number is: ", output)
