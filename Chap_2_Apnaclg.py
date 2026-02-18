# Index means position number of elements or characters in different data types like strings,lists or tuples.
# str= "Apna College"
# print(str[:4])    #Ending index is not included
# print(str[5:])
# print(str[5:len(str)])


# str2="apple"
# print(str2[-3:-1]
# print(str2[-5:-1])
# print(str2[-5:])

# str="Hello World"
# print(str.replace("Hello","Welcome"))
# print(str)
# print(str.replace("o","a"))

# str="I am learning python"
# print(str.find("n"))
# print(str.find("am"))

# str="I am Bilal I am a student"
# print(str.count("I"))

# QUESTION 1
# Program to input user's first name and prints its length
name=input("Enter name : ")
print("The length is :" , len(name))

# QUESTION 2
# Program to find the occurrence of '$' in a string
str="ds$jf$jsjaja%$lal#$shk"
print(str.count("$"))

# age = 20
# if age>= 18:
#     print("Can apply for licence.")
#     print("Can vote.")

# if True:
#     print("Hello")

# light = "yellow"
# if light == "red":
#     print("Stop")
# elif light == "green":
#     print("Go")
# elif light == "yellow":
#     print("wait")
#

# num = 5
# if num > 2:
#     print("greater than 2.")
# if num > 3:
#     print("greater than 3.")
#
# num = 6
# if num > 3 :b
#     print("greater than 3.")
# elif num > 4 :
#     print("greater than 4.")

# light = "pink"
# if light == "green":
#     print("go.")
# elif light == "yellow":
#     print("wait.")
# elif light == "red":
#     print("stop.")
# else:
#     print("Light is broken !")

# age = 16
# if age >= 18:
#     print("Can vote!")
# else:
#     print("Cannot vote!")

# PROGRAM TO GIVE GRADES TO STUDENTS
# marks = float(input("Enter your marks : "))
# if marks >= 90:
#     grade = "A"
# elif (marks >= 80 and marks < 90):
#     grade = "B"
# elif (marks >= 70 and marks < 80):
#     grade = "C"
# elif (marks >= 60 and marks < 70):
#     grade = "D"
# elif (marks >= 50 and marks < 60):
#     grade = "E"
# else:
#     grade = "Fail"
# print(f"Your Grade is {grade}.")

# age = int(input("Enter your age : "))
# if age >= 18:
#     if age >= 80:
#         print("Cannot drive.")
#     else:
#         print("Can drive.")
# else:
#     print("Cannot drive.")

# QUESTION 1
# PROGRAM TO CHECK A NUMBER IS EVEN OR ODD
n = int(input("Enter the number : "))
if (n % 2 == 0):
    num = "Even"
else:
    num = "Odd"
print(f"The Number is {num}.")

# QUESTION 2
# PROGRAM TO FIND GREATEST OF 3 NUMBERS
n1 = float(input("Enter First Number : "))
n2 = float(input("Enter Second Number : "))
n3 = float(input("Enter Third Number : "))
if (n1 > n2 and n1 > n3):
    print("The First Number is Greatest that is", n1)
elif n2 > n3:
    print("The Second Number is Greatest that is", n2)
else:
    print("The Third Number is Greatest that is", n3)

# QUESTION
# PROGRAM TO FIND GREATEST OF 4 NUMBERS
n1 = float(input("Enter First Number : "))
n2 = float(input("Enter Second Number : "))
n3 = float(input("Enter Third Number : "))
n4 = float(input("Enter Fourth Number : "))
if (n1 > n2 and n1 > n3 and n1 > n4):
    print("The First Number is Greatest that is", n1)
elif (n2 > n3 and n2 > n4):
    print("The Second Number is Greatest that is", n2)
elif (n3 > n4):
    print("The Third Number is Greatest that is", n3)
else:
    print("The Fourth Number is Greatest that is", n4)

# QUESTION
# PROGRAM TO CHECK A NUM IS MULTIPLE OF 7 OR NOT.
n = int(input("Enter the number : "))
if n % 7 == 0:
    print(f"{n} is a multiple of 7.")
else:
    print(f"{n} is not a multiple of 7.")
