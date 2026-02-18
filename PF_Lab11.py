# PROGRAMMING EXERCISE
# QUESTION 1
# family = {
#     'father':'Ahmed',
#     'mother':'Arifa',
#     'siblings':{'brother' : 'Usman', 'sister' : 'Aliza'},
# }
# print("Family : ", family)
#
# family.update({
#     'paternal grandparents' : {'grandfather':'ALi', 'grandmother':'Asma'},
#     'maternal grandparents' : {'grandfather':'Danish', 'grandmother':'Dua'},
#     'paternal uncle and aunt' : {'uncle':'Ahad', 'aunt':'Salma'},
#     'maternal uncle and aunt' : {'uncle':'Shahid', 'aunt':'Zoya'}
# })
# print("Updated family :")
# for i, j in family.items():
#     print(i ,';', j)
# QUESTION 2
# def create_phone_directory():
#     phone_directory = {"Father": "+1234567890","Mother": "+1234567891",
#                        "Friend1": "+1234567892","Friend2": "+1234567893",
#                        "Friend3": "+1234567894","Friend4": "+1234567895",
#                        "Friend5": "+1234567896","Friend6": "+1234567897",
#                        "Friend7": "+1234567898","Friend8": "+1234567899",
#                        "Friend9": "+1234567800","Friend10": "+1234567801"}
#     return phone_directory
#
# def delete_member(phone_directory, name):
#     if name in phone_directory:
#         del phone_directory[name]
#         print(f"{name} has been removed")
#     else:
#         print(f"{name} is not found")
# # initial phone directory
# phone_directory = create_phone_directory()
# for i, j in phone_directory.items():
#     print(i, ':', j)
# # delete a member
# delete_member(phone_directory, 'Friend5')
# # Total no. of members in directory
# print("Total number of members : ", len(phone_directory))



# QUESTION 3
# def hexASCII():
#     for i in range(ord('a'), ord('z') + 1): # loop from a to z in the form of Unicode
#         hex_value = format(i, 'x') # convert unicode to hexadecimal
#         print(f"{chr(i)} : {hex_value}")
# hexASCII()


# QUESTION 4
# favorite_dishes = {
#     'Pizza':'Lava Pizza',
#     'Burger':'Zinger Burger',
#     'Biryani':'Chicken Biryani',
#     'Tikka':'Beef Malai Tikka',
#     'Pasta':'Creamy Pasta'
# }
# dishes_cooked = {
#     'Biryani':'Monday',
#     'Karahi':'Tuesday',
#     'Sandwich':'Wednesday',
#     'Pasta':'Thursday',
#     'Tikka':'Friday'
# }
# dishes_of_choice = [dish for dish in favorite_dishes if dish in dishes_cooked]
# print("Dishes of your choice to be cooked in next week:")
# for dish in dishes_of_choice:
#     print(f'-{dish}')
# print('No. of dishes of your choice to be cooked in next week : ', len(dishes_of_choice))

# QUESTION 5
# def guests(guest_list, guest_name, members):
#     guest_list[guest_name] = members
#
# def common_guests(parents_list, my_list):
#     common = {}
#     for guest in parents_list.keys():
#         if guest in my_list.keys():
#             common[guest] = parents_guest_list[guest]
#     return common
#
# def total_guests(guest_list):
#     total = 0
#     for members in guest_list.values():
#         total += members
#     return total
#
# parents_guest_list = {}
# my_guest_list = {}
#
# guests(parents_guest_list, 'Uncle John', 5)
# guests(parents_guest_list, 'Aunt Mary', 3)
# guests(parents_guest_list, 'Family Friend James', 4)
# guests(parents_guest_list, 'Neighbour Ali', 2)
#
# guests(my_guest_list, 'Uncle John', 5)
# guests(my_guest_list, 'Aunt Mary', 3)
# guests(my_guest_list, 'Cousin Paul', 3)
# guests(my_guest_list, 'Neighbour Ali', 2)
# # dictionary merging
# unique = {**parents_guest_list, **my_guest_list, **common_guests(my_guest_list, parents_guest_list)}
# print("Total unique guests with family members :",total_guests(unique))
# # number of common guests
# common = common_guests(parents_guest_list, my_guest_list)
# print("Number of common guests with their family members : ", total_guests(common))
# print("List of common guests : ", list(common.keys()))