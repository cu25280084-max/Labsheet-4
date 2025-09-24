# Q11_Student_dictionary
students = {}   # empty dictionary

n = int(input("Enter number of students: "))  

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks   # add key-value pair to dictionary

print("Student Dictionary:", students)
