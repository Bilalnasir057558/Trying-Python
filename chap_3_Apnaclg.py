# marks=[1.3, 3.5, 3.9, 5.2, 7.6]
# print(marks)
# print(marks[0])
# print(marks[1])
# print(len(marks))

# student=["Bilal", 89.6, 19, "Karachi"]
# print(student)
# student[0]="Usman"
# print(student)

# marks=[45, 34, 65, 75, 23]
# print(marks[:2])
# print(marks[1:])
# print(marks[1:3])
# print(marks[-3:-1])

# list=[1, 2, 3]
# list.append(4)
# print(list)

# list=[2, 1, 3]
# print(list.append(4))
# print(list.sort(reverse=True))
# print(list)

# l=['a', 'd', 'e', 'f', 'c', 'b']
# l.sort()
# print(l)
# l.sort(reverse=True)
# print(l)

# list=[2,3,4,6,8]
# list.reverse()
# print(list)
 
# list=[2, 1, 3]
# list.insert(1,5)
# print(list)
# list.pop(1)
# print(list)

# QUESTION 1
# WAP to ask the user to enter names of their 3 favourite movies & store them in a list
mov=[]
m1=input("Enter first movie : ")
m2=input("Enter second movie : ")
m3=input("Enter third movie : ")
mov.append(m2)
mov.append(m3)
print(mov)

# QUESTION 2
# WAP to program to check if a list contains a palindrome of elements 
l1=[1, 2, 3, 2, 1]
l2=l1.copy()
l2.reverse()
if(l2==l1):
    print("Palindrome")
else:
    print("Not Found")

# QUESTION 3
# Write a program to count the numbers of students with the grade "A" in the following tuple.
students=('A', 'B', 'A', 'C', 'A', 'D')
print(students.count('A'))

# QUESTION 4
# Store the above values in a list & store them from "A" to "D".
students=['A', 'B', 'A', 'C', 'A', 'D']
students.sort()
print(students)

