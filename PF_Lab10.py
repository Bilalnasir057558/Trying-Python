# Examples

# def numChars(filename):
# file = open("Sample.txt", 'r')
# content = file.read()
# print(content)
# file.close()

# def numChars(filename):
#     file = open(filename, 'r')
#     content = file.read()
#     file.close()
#     return len(content)
#
# print("No. of characters in file", numChars("sample.txt"))

# f = open("Sample.txt", 'r')
# data = f.read(5)
# print(data)
# f.close()

# f = open("Sample.txt", "r")
# line1 = f.readline()
# line2 = f.readline()
# print(line1)
# print(line2)
# f.close()

# f = open("Sample.txt", "r")
# data = f.read()
# print(data)
# l1 = f.readline()
# print(l1)

# f = open("Demo.txt", 'w')
# f.write("Hello, my name is M.Bilal.\nI am learning C#.")
# f = open("Sample.txt", "a")
# f.write("\nThen I will move to JS.")
# f.close()

# f = open("Sample.txt" ,"r+")
# f.write("That")
# print(f.read())
# f.close()

# f = open("Sample.txt", 'w+')
# f.write("Hello, My name is Bilal.")
# print(f.read())
# f.close()
# import os
# f = open("Demo.txt", "a+")
# print(f.read())
# f.write("Hi, good morning")
# f.read()
# os.remove("Demo.txt")
# os.remove("Sample.txt")

# QUESTION 1
# def stats(file_name):
#     file = open(file_name, 'r')
#     data = file.read()
#     line_count = data.count('\n') + 1
#     words = data.split()
#     print("Line Count : ",line_count)
#     print("Word Count : ",len(words))
#     print("Character Count : ",len(data))
# stats("Demo.txt")

# QUESTION 2
# def distribution(file_name):
#     file = open(file_name, 'r')
#     data = file.read()
#     grades_list = data.split()
#     unique_grades = sorted(set(grades_list))
#     for grade in unique_grades:
#         print(f"Students got {grade} {grades_list.count(grade)}")
# distribution('grades.txt')

# QUESTION 3
def duplicate(file_name):
    file = open(file_name, 'r')
    data = file.read()
    data_list = data.split()
    unique_words = set()
    for word in data_list:
        if word in unique_words:
            return True
        unique_words.add(word)
    return False
print(duplicate("Demo.txt"))

# QUESTION 4
# def abc(file_name):
#     file = open(file_name, 'r')
#     data = file.read()
#     file.close()
#     data_list = data.split()
#     modified_list = []
#     for word in data_list:
#         if len(word) == 4:
#             modified_list.append('xxxx')
#         else:
#             modified_list.append(word)
#     modified_data = ' '.join(modified_list)
#     file = open(file_name, 'w')
#     file.write(modified_data)
#     file.close()
# abc('abc.txt')















