# Exercise 
# 3.1
names=["sadiq","noman","ali"]
print(names[0])
print(names[1])
print(names[2])

# 3.2
friends=["sadiq","noman","ali"]
print(f"Hello , {friends[0].title()}!")
print(f"Hello , {friends[1].title()}!")
print(f"Hello , {friends[2].title()}!")

# 3.3
car=["honda","city","revo"]
print(f"My father has {car[0].title()}.")
print(f"She will buy {car[1].title()}.")
print(f"I recently bought a {car[2].title()} car.")

# we can not access the deleted item in a list after using del statement.
# del list_name[idx]
# If we want to access the deleted value then we can use pop method.
# pop()
# If we do not know the index of the element we want to delete then we can use remove().
# remove() only deletes first occurrence of element.

# EXERCISE
# 3.4
#  If you could invite anyone, living or deceased, to dinner, who 
# would you invite? Make a list that includes at least three people you’d like to 
# invite to dinner. Then use your list to print a message to each person, inviting 
# them to dinner.
people=['sadiq','noman','faraz']
print(f"{people[0].title()} , please come to dinner. ")
print(f"{people[1].title()} , please come to dinner. ")
print(f"{people[2].title()} , please come to dinner. ")

# 3.5
#  You just heard that one of your guests can’t make the 
# dinner, so you need to send out a new set of invitations. You’ll have to think of 
# someone else to invite.
# •	 Start with your program from Exercise 3-4. Add a print() call at the end 
# of your program stating the name of the guest who can’t make it.
# •	 Modify your list, replacing the name of the guest who can’t make it with 
# the name of the new person you are inviting.
# •	 Print a second set of invitation messages, one for each person who is still 
# in your list.

# Invite some people to dinner
people=['sadiq','noman','faraz']
print(f"{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

print(f"\nSorry, {people[1].title()} can't make it to dinner.")

# Noman can not make it! Let's invite Ali instead.
del people[1]
people.insert(1 ,"Ali")

# Print the invitation again
print(f"\n{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

# 3.6
#  You just found a bigger dinner table, so now more space is 
# available. Think of three more guests to invite to dinner.
# •	 Start with your program from Exercise 3-4 or Exercise 3-5. Add a print()
# call to the end of your program informing people that you found a bigger 
# dinner table.
# •	 Use insert() to add one new guest to the beginning of your list.
# •	 Use insert() to add one new guest to the middle of your list.
# •	 Use append() to add one new guest to the end of your list.
# •	 Print a new set of invitation messages, one for each person in your list.
# Invite some people to dinner
people=['sadiq','noman','faraz']
print(f"{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

print(f"\nSorry, {people[1].title()} can't make it to dinner.")

# Noman can not make it! Let's invite Ali instead.
del people[1]
people.insert(1 ,"Ali")

# Print the invitation again
print(f"\n{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

print(f"\nWe have found a bigger dinner table!")
people.insert(0,"Ahad")
people.insert(2,"Hamid")
people.append("Burhan")

print(f"\n{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")
print(f"{people[3].title()} , please come to dinner.")
print(f"{people[4].title()} , please come to dinner.")
print(f"{people[5].title()} , please come to dinner.")

# 3.7
#  You just found out that your new dinner table won’t 
# arrive in time for the dinner, and you have space for only two guests.
# •	 Start with your program from Exercise 3-6. Add a new line that prints a 
# message saying that you can invite only two people for dinner.
# •	 Use pop() to remove guests from your list one at a time until only two 
# names remain in your list. Each time you pop a name from your list, print 
# a message to that person letting them know you’re sorry you can’t invite 
# them to dinner.
# •	 Print a message to each of the two people still on your list, letting them 
# know they’re still invited.
# •	 Use del to remove the last two names from your list, so you have an empty 
# list. Print your list to make sure you actually have an empty list at the end 
# of your program
people=['sadiq','noman','faraz']
print(f"\n{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

print(f"\nSorry, {people[1].title()} can't make it to dinner.")

# Noman can not make it! Let's invite Ali instead.
del people[1]
people.insert(1 ,"Ali")

# Print the invitation again
print(f"\n{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")

print(f"\nWe have found a bigger dinner table!")
people.insert(0,"Ahad")
people.insert(2,"Hamid")
people.append("Burhan")

print(f"{people[0].title()} , please come to dinner.")
print(f"{people[1].title()} , please come to dinner.")
print(f"{people[2].title()} , please come to dinner.")
print(f"{people[3].title()} , please come to dinner.")
print(f"{people[4].title()} , please come to dinner.")
print(f"{people[5].title()} , please come to dinner.")

print(f"\nSorry I can only invite two people.")

p5=people.pop(5)
print(f"\nSorry {p5} , I can't invite you to dinner. ")
p4=people.pop(4)
print(f"Sorry {p4} , I can't invite you to dinner. ")
p3=people.pop(3)
print(f"Sorry {p3} , I can't invite you to dinner. ")
p2=people.pop(2)
print(f"Sorry {p2} , I can't invite you to dinner. ")

print(f"\n{people[0].title()} , you are still invited")
print(f"{people[1].title()} , you are still invited")

del people[0] #first the element at index 0 is deleted then the element after it was also placed at index 0
del people[0]

#prove that the index is empty
print("\n",people)

# sort method is used to permanently organize our list in ascending order 
# whereas sorted function is used to temporarily sort it. As we are temporary change it
# so we can either store it in a var. or use print()
# list_name.sort()
# sorted(list_name)

# Exercise 3.8

places=['turkey', 'makkah', 'canada', 'japan', 'korea']
print("\nThe original list: ")
print(places)
print("\nAlphabetically Sorted List: ")
print(sorted(places))
print("\nThe original list: ")
print(places)
print("\nReverse Alphabetical Order:")
print(sorted(places,reverse=True))
print("\nThe original list: ")
print(places)
places.reverse()
print("\nReversed :")
print(places)
places.reverse()
print("\nThe original list:")
print(places)
places.sort()
print("\nAlphabetically Sorted List:")
print(places)
places.sort(reverse=True)
print("\nReverse Alphabetical Order:")
print(places)

# 3.9
people=['sadiq','noman','faraz']
print(f"{people[0].title()} , please come to dinner. ")
print(f"{people[1].title()} , please come to dinner. ")
print(f"{people[2].title()} , please come to dinner. ")
print(f"\nI am inviting {len(people)} people at the dinner")

# 3.10
city=['karachi', 'lahore', 'multan', 'quetta']
city.append('larkana')
city.insert(0,'islamabad')
print(city) #['islamabad', 'karachi', 'lahore', 'multan', 'quetta', 'larkana']
del city[2] #lahore removed ['islamabad', 'karachi', 'multan', 'quetta', 'larkana']
city.pop(3) #quetta removed  ['islamabad', 'karachi', 'multan', 'larkana']
city.pop() #removes last element i.e larkana
city.remove('multan')
print(city)
city.sort(reverse=True)
print(city)
city.sort()
print(city)
print(sorted(city,reverse=True))
print(sorted(city))
city.reverse()
print(city)
print(len(city))











