# QUESTION 1
# original_list = [10, 22, 44, 23, 4]
# new_list = original_list.copy()
# print(new_list)

# QUESTION 2
# list = [2, 3, 4]
# list.extend([5, 6])
# print(list)
# list2 = list.copy()
# print(list2)
# list.clear()
# print(list)
# print(list2)

# QUESTION 3
# def cube_no():
#     list = []
#     for i in range(1, 31):
#         list.append(i ** 3)
#     print(list[:6])
#     print(list[-6:])
# cube_no()

# QUESTION 4
# list1 = [2, 1, 3, 5]
# list2 = [6, 4, 3]
# list1.extend(list2)       # using extend() to add elements of lis2 in lis1
# list1.sort()               # displaying elements of list after sorting
# for i in list1:
#     print(i, end=" ")
# print("\r")

# PROGRAMMING EXERCISE
# QUESTION 1
# list = [2, 1, 3, 5, 4, 3, 8]
# list2 = [1, 10, 15]
# list.extend(list2)               # adding elements of list2 to list using extend()
# print(list)
# list.sort()                     # sorting the list in ascending order using sort()
# print(list)
# list.insert(0, 100)              # inserting 100 at index 0 using insert()
# print(list)
# list.remove(100)                    # removes 1st occurrence of 100 using remove()
# print(list)
# list.pop()                      # removes the last element
# print(list)
# del list2                            # deleting the list2 using del keyword

# QUESTION 2
from math import *
#  # (a)
# l = 16
# a_deg = 75
# a_rad = a_deg * (pi/180)
# h = l * sin(a_rad)
# print(f"The height of ladder is {round(h)} feet.")
# # (b)
# l = 20
# a_deg = 0
# a_rad = a_deg * (pi/180)
# h = l * sin(a_rad)
# print(f"The height of ladder is {round(h)} feet.")
# # (c)
# l = 24
# a_deg = 45
# a_rad = a_deg * (pi/180)
# h = l * sin(a_rad)
# print(f"The height of ladder is {round(h)} feet.")
# # (d)
# l = 24
# a_deg = 80
# a_rad = a_deg * (pi/180)
# h = l * sin(a_rad)
# print(f"The height of ladder is {round(h)} feet.")

# QUESTION 3
# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# middle_index = len(lst) // 2
# middle_element = lst[len(lst) // 2]
# print(middle_index)
# print(middle_element)
# lst.sort(reverse=True)
# print(lst)
# lst.append(lst.pop(0))
# print(lst)



# QUESTION 4
# list
# monthsL = ['Jan', 'Feb', 'Mar', 'May']
# monthsT = ('Jan', 'Feb', 'Mar', 'May')
# monthsL.insert(3, 'Apr') #(a)
# monthsL.append('Jun') #(b)
# monthsL.pop() #(c)
# monthsL.pop(1) #(d)
# monthsL.reverse() #(e)
# monthsL.sort() #(f)
# print(monthsL)
# # tuple (expect errors)
# monthsT.insert(3, 'Apr') #(a)
# monthsT.append('Jun') #(b)
# monthsT.pop() #(c)
# monthsT.pop(1) #(d)
# monthsT.reverse() #(e)
# monthsT.sort() #(f)
# print(monthsT)

# QUESTION 5
# a = 6 #(a)
# b = 7
# c = (a + b)/2 #(b)
# inventory = ['papers', 'staples', 'pencils'] #(c)
# first, middle, last = 'John', 'Fitzgerald', 'Kennedy' #(d)
# fullname = first + " " + middle + " " + last #(e)
# print(fullname)


# PRACTICE
# list1 = [1, 2, 3, 4]
# list2 = list1
# print(list1)
# print(list2)

# list = [2,3,4]
# list.extend([5,7,8])
# print(list)
# list2 = list.copy()
# print(list2)
# list.clear()
# print(list)

# def cube():
#     cube = []
#     for i in range(1, 31):
#         c = i**3
#         cube.append(c)
#     print(cube[:6])
#     print(cube[-6:])
# cube()

# l1 = [2,1,3,5]
# l2 = [6,4,3]
# l1.extend(l2)
# for i in range(len(l1)):
#     print(l1[i], end=" ")

# list = [5,4,8,2,9, 12, 54, 32]
# for i in range(len(list)):
#     for j in range(len(list)):
#         if list[i] > list[j+1]:
#             temp = list[i]
#             list[i] = list[j+1]
#             list[j+1] = temp
#             print(list)
