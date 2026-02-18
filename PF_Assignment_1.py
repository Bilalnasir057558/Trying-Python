# QUESTION 1
# rows = int(input("Enter number of rows : "))
# for i in range(rows , 0, -1):
#     for spaces in range(rows-i):
#         print(" ", end=" ")
#     for k in range(1, i+1):
#         print("*", end=" ")
#     for j in range(1, i):
#         print("*", end=" ")
#     print()

# QUESTION 2
# for i in range(11, 42, 5):
# #     print(i, end=" ")
# print()
# for i in range(3, 34, 5):
#     print(i, end=" ")
# print()
# for i in range(20, 10, -3):
#     if i == 11:
#         print(i, end=" ")
#     else:
#         print(i,i, end=" ")

# QUESTION 3
# for i in range(1, 10):
#     for j in range(1, i+1):
#         print(i, end="")
#     print()

# QUESTION 5
# amount = int(input("Enter amount in rupees : "))
# while True:
#     t = amount//1000
#     print(f"1000's in the given amount is : {t}")
#     amount = amount-(t*1000)
#     f_h= amount//500
#     print(f"500's in the given amount is : {f_h}")
#     amount = amount-(f_h*500)
#     h = amount//100
#     print(f"100's in the given amount is : {h}")
#     amount = amount-(h*100)
#     f_f = amount//50
#     print(f"50's in the given amount is : {f_f}")
#     amount = amount-(f_f*50)
#     te = amount//10
#     print(f"10's in the given amount is : {te}")
#     amount = amount-(te*10)
#     five = amount//5
#     print(f"1000's in the given amount is : {five}")
#     amount = amount-(five*5)
#     two = amount//2
#     print(f"2's in the given amount is : {two}")
#     amount = amount-(two*2)
#     one = amount//1
#     print(f"1's in the given amount is : {one}")
#     break

# QUESTION 6
# n = 24
# if n % 2 != 0:
#     a = 'Karachi'
# elif n % 2 == 0 and 2 <= n <= 5:
#     a = 'Lahore'
# elif n % 2 ==0 and 6 <= n <= 20:
#     a = 'Islamabad'
# elif n % 2 == 0 and n > 20:
#     a = 'Pakistan'
# print(a)

# QUESTION 7
# age = int(input('Enter your age : '))
# if age >= 18:
#     license = input('Do you have a driving license?(yes/no) : ').lower()
#     if license == 'yes':
#         print('You are eligible to drive.')
#     else:
#         print("You can't drive without a license.")
# else:
#     print('You are not eligible to drive.')

# QUESTION 8
# l = [5, 10, -3, 7, -2, 9, -8, 4, -11]
# for i in l:
#     if i < 0:
#         print(f"Skipping negative number that is {i}.")
#     elif i > 10:
#         break
#     elif i <= 10:
#         print(i)

# QUESTION 9
# balance = 10000
# attempts = 4
# used_attempt = 0
# while True:
#     print(f"\nCurrent Balance = {balance}"
#           f"\nUsed Attempts = {used_attempt} out of 4")
#
#     amount_withdraw = int(input("\nEnter amount to withdraw : Rs."))
#     if balance == 0:
#         print("Your balance is 0.\nGood Bye!")
#         break
#
#     elif amount_withdraw > balance:
#         print("\nYour balance is insufficient! Enter sufficient amount! ")
#         continue
#
#     elif used_attempt > attempts:
#         print("Withdrawal limit reached.")
#         break
#
#     elif amount_withdraw <= balance and used_attempt <= attempts:
#         print("Transaction complete.")
#         balance -= amount_withdraw
#         used_attempt += 1

# num_rows = int(input("How many rows do you want? "))
# for row in range(num_rows, 0, -1):
#     for blank_space in range(num_rows - row):
#         print(" ", end=" ")
#     for left_star in range(1, row + 1):
#         print("*", end=" ")
#     for right_star in range(1, row):
#         print("*", end=" ")
#     print()

# for num in range(11, 42, 5):
#     print(num, end=" ")
# print()
# for num in range(3, 34, 5):
#     print(num, end=" ")
# print()
# for num in range(20, 10, -3):
#     if num == 11:
#         print(num, end=" ")
#     else:
#         print(num, num, end=" ")
#
# for outer in range(1, 10):
#     for inner in range(1, outer + 1):
#         print(outer, end="")
#     print()

# total_amount = int(input("Please enter the total amount: "))
# while True:
#     thousands = total_amount // 1000
#     print(f"Number of 1000 rupee notes: {thousands}")
#     total_amount -= (thousands * 1000)
#     five_hundreds = total_amount // 500
#     print(f"Number of 500 rupee notes: {five_hundreds}")
#     total_amount -= (five_hundreds * 500)
#     hundreds = total_amount // 100
#     print(f"Number of 100 rupee notes: {hundreds}")
#     total_amount -= (hundreds * 100)
#     fifties = total_amount // 50
#     print(f"Number of 50 rupee notes: {fifties}")
#     total_amount -= (fifties * 50)
#     tens = total_amount // 10
#     print(f"Number of 10 rupee notes: {tens}")
#     total_amount -= (tens * 10)
#     fives = total_amount // 5
#     print(f"Number of 5 rupee coins: {fives}")
#     total_amount -= (fives * 5)
#     twos = total_amount // 2
#     print(f"Number of 2 rupee coins: {twos}")
#     total_amount -= (twos * 2)
#     ones = total_amount // 1
#     print(f"Number of 1 rupee coins: {ones}")
#     break

# number = 24
# if number % 2 != 0:
#     city = 'Karachi'
# elif number % 2 == 0 and 2 <= number <= 5:
#     city = 'Lahore'
# elif number % 2 == 0 and 6 <= number <= 20:
#     city = 'Islamabad'
# else:
#     city = 'Pakistan'
# print(city)

# user_age = int(input('Please enter your age: '))
# if user_age >= 18:
#     has_license = input('Do you possess a valid driving license? (yes/no): ').lower()
#     if has_license == 'yes':
#         print('You are permitted to drive.')
#     else:
#         print('You cannot drive without a valid license.')
# else:
#     print('You are not of legal age to drive.')

# numbers = [5, 10, -3, 7, -2, 9, -8, 4, -11]
# for value in numbers:
#     if value < 0:
#         print(f"Skipping number: {value}")
#     elif value > 10:
#         break
#     else:
#         print(f"{value}")
#
# current_balance = 10000
# max_attempts = 4
# attempts_used = 0
# while True:
#     print(f"\nAvailable Balance: {current_balance}"
#           f"\nAttempts Used: {attempts_used} out of {max_attempts}")
#
#     withdrawal_amount = int(input("\nEnter the amount : Rs. "))
#
#     if current_balance == 0:
#         print("Your balance is empty!")
#         break
#
#     elif withdrawal_amount > current_balance:
#         print("Insufficient balance! Try a smaller amount.")
#         continue
#
#     elif attempts_used >= max_attempts:
#         print("You have reached your withdrawal limit.")
#         break
#
#     else:
#         print("Withdrawal successful.")
#         current_balance -= withdrawal_amount
#         attempts_used += 1
