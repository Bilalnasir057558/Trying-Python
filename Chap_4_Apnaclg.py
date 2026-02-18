# info = {"name":"Bilal" , "age":19, "marks":89.6, "subjects":["python", "C++", "java"] , "topics":("sets", "dictionary")}
# print(type(info))
# print(info["name"])
# print(info["age"])
# print(info["marks"])
# info["name"] = "Usman"
# info["surname"] = "Nasir"
# print(info)
#
# null_dict = {}
# print(null_dict)
# null_dict["name"] = "Bilal"
# print(null_dict)
#
# dict = {"name":"bilal", "subjects":{"maths":92 , "chem":91, "phy":89}}
# print(dict)
# print(dict["subjects"])
# print(dict["subjects"]["chem"])
from time import perf_counter_ns

# dict = {"name":"Bilal", "age":19}
# print(dict.keys())
# print(list(dict.keys()))
# print(len(dict.keys()))
# print(dict.values())
# print(list(dict.values()))
# print(dict.items())
# print(list(dict.items()))

# dict = {"class":"six", "marks":91}
# list = list(dict.items())
# print(list[0])
# print(list[-1])
# print(list)

# dict = {"name":"bilal", "age":19}
# print(dict["name"])
# print(dict.get("name"))
#
# dictionary = {"name":"bilal", "age":19}
# dictionary.update({"city":"karachi"})
# print(dictionary)

# Set
# set = {1, 3, 3, 'hello', 'age', 'hello'}
# print(set)
# print(type(set))
# print(len(set))
# set1 = set()  # Empty set
# print(set1)
# print(type(set1))

# set1 = set()
# set1.add(1)
# set1.add(2)
# set1.add('bilal')
# set1.add('nasir')
# print(set1)
# set1.remove('nasir')
# print(set1)
# set1.clear()
# print(set1)
# print(len(set1))
# set = {'hello', 'bilal', 'python'}
# print(set.pop())
# print(set)
# set1 = {1,3,6,8}
# set2 = {3,5,6,7}
# union = set1.union(set2)
# print(f"Union of Sets is {union}")
#
# set1 = {1,3,6,8}
# set2 = {3,5,6,7}
# intersection = set1.intersection(set2)
# print(f"Intersection of Sets is {intersection}")
#
# print(set1)
# print(set1)

# EXERCISE
# QUESTION 1
# Store following words meanings in python dictionary.
# words_meanings = {
#     'cat': 'a small animal',
#     'table': ['a piece of furniture', 'list of facts and figures ']
# }
# print(words_meanings)
#
# # QUESTION 2
# classroom = {'python', 'java', 'c++', 'python', 'javascript', 'java', 'python', 'java'}
# print(f"The classrooms needed by all students are {len(classroom)}")
#
# # QUESTION 4
# info = {}
# math = float(input("Enter your maths marks : "))
# chem = float(input("Enter your chemistry marks : "))
# phy = float(input("Enter your physics marks : "))
# info.update({'Math': math})
# info.update({'Chemistry': chem})
# info.update({'Physics': phy})
# print(info)
#
# # QUESTION 5
# # 1st Method
# values = {9, '9.0'}
# print(values)
#
# # 2nd Method (By using data types)
# values = {('float', 9.0) ,
#           ('int', 9)}
# print(values)



