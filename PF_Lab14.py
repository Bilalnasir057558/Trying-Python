# QUESTION 1
# l1 = [70, 80, 90, 100]
# l2 = [3, 5, 8]
#
# try:
#     for i in range(len(l1)+1):
#         print(f"{l1[i]}/{l2[i]} = {l1[i]/l2[i]}")
# except IndexError:
#     print("IndexError: You tried to access an index out of range!")
# except ArithmeticError:
#     print("ArithmeticError: Any arithmetic error occurred!")

# QUESTION 2
# try:
#     data = input("Enter text (or press ctrl+z to trigger EOFError)")
#     print("You entered:", data)
# except EOFError:
#     print("EOFError: No input is provided, reached end of file")

# QUESTION 3
# try:
#     exec("""
#     def main_menu():
#     print("Indentation error")
#     """)
# except IndentationError:
#     print("IndentationError: Correct the indentation!")

# QUESTION 4
# try:
#     file = open("no_file.txt", "r")
#     data = file.read()
#     print(data)
# except IOError:
#     print("IOError: File not Found")