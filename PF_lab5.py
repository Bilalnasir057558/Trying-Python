# PROBLEM 1
# count = 0
# f = eval(input("Enter your final condition where you want to "
#                "break the loop : "))
# while count < f:
#     print(f"The value of count is {count}")
#     count += 1
#     print(f"I am using while loop {count} time.")

# PROBLEM 3
# n = int(input("Enter the value to execute the while loop : "))
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
# print("The sum is ", sum)

# PROBLEM 4
# i = 0
# f = 10
# while i < f:
#     print(i, 'is less than final condition')
#     i += 1
# else:
#     print(i, 'is not less than final condition')

# PROBLEM 5
# def square(x):
#     res = (x**2)+1
#     return res
# print(square(5))

# PROGRAMMING EXERCISE
# QUESTION 1
# i = 1
# while i <= 100:
#     if i % 2 != 0:
#         print(i, end=" ")
#     i += 1

# QUESTION 2(a)
# i = 1
# while i <= 4:
#     j = 1
#     while j <= 14:
#         print('*',end="")
#         j += 1
#     i += 1
#     print()
#
# i = 1
# while i <= 4:
#     print(" " * 20, end="")
#     j = 1
#     while j <= 14:
#         print('*', end="")
#         j += 1
#     i += 1
#     print()

# QUESTION 2(b)
# i = 1
# while i <= 8:
#     j = 1
#     while j <= i:
#         print('*',end="")
#         j += 1
#     i += 1
#     print()

# QUESTION 2(c)
# i = 8
# while i >= 1:
#     j = 1
#     while j <= i:
#         print('*', end="")
#         j += 1
#     i -= 1
#     print()

# QUESTION 3
# def fact(n):
#     factorial = 1
#     if n == 0 or n == 1:
#         return 1
#     else:
#         for i in range(2, n+1):
#             factorial *= i
#     return factorial
#
# i = 0
# while i <= 10:
#     print(f"Factorial of {i} = {fact(i)}")
#     i += 1