# Exercise 
# 4.1
pizzas=['tikka', 'fajita', 'spicy']
for pizza in pizzas:
    print(pizza)
print("\n")
for pizza in pizzas:
    print(f"I like {pizza} pizza.")
print("\nI really love to eat pizza!")

# 4.2
animals=['cow', 'goat', 'sheep']
for animal in animals:
    print(animal)
print("\n")
for animal in animals:
    print(f"{animal.title()} is a good pet.")
print("\nAll these animals are herbivores.")
 
 # some examples 
# list1=list(range(1,6))
# print(list1)

# even=list(range(2,11,2))
# print(even)

# squares=[]
# for value in range(1,11):
#     squares.append(value**2)
# print(squares)

# digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
# print(min(digits))
# print(max(digits))
# print(sum(digits))

# A list comprehension combines the 
# for loop and the creation of new elements into one line, and automatically 
# appends each new element.
# squares=[value**2 for value in range(1,11)]
# print(squares)

# 4.3
for value in range(1,21):
    print(value)

# 4.4
numbers=list(range(1,1_000_001))
for number in numbers:
    print(number)

# 4.5
numbers=list(range(1,1_000_001))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# 4.6
odd_numbers=list(range(1,20,2))
print(odd_numbers)
for value in odd_numbers:
    print(value)

# 4.7
m3=list(range(3,31,3))
for value in m3:
    print(value)

# 4.8
cubes=[]
for value in range(1,11):
    cube=value**3
    cubes.append(cube)
for numbers in cubes:
    print(numbers)

# 4.9
cubes=[value ** 3 for value in range(1,11)]
print(cubes)

# 4.10
animals=['cow', 'goat', 'sheep', 'bull', 'camel']
print("The first three items in the list are:")
for animal in animals[:3]:
    print(animal.title())
print("\nThree items from the middle of the list are:")
for animal in animals[1:4]:
    print(animal.title())
print("\nLast three items from the list are:")
for animal in animals[-3:]:
    print(animal.title())
    
# 4.11
pizzas=['tikka', 'fajita', 'spicy']
friends_pizzas=pizzas[:]
pizzas.append('cheese')
friends_pizzas.append('chicken')
print("\nMy favourite pizzas are:")
for pizza in pizzas:
    print(f"-",pizza)
print("\nMy friends favourite pizzas are:")
for pizza in friends_pizzas:
    print(f"-",pizza)
 
# 4.13
foods=('biryani', 'karahi', 'pizza', 'burger', 'ice cream')
print("Foods offered by restaurant:")
for food in foods:
    print(f"- {food.title()}")

foods=('pulao', 'qorma', 'pizza', 'burger', 'ice cream')
print("\nRevised Menu:")
for food in foods:
    print(f"- {food.title()}")