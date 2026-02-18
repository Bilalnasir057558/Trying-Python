# from random import *
# print(random())
# print(randint(1, 100))
# print(uniform(1, 100))
# items = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# shuffle(items)
# print(items)
# x = sample(items, 1)
# print(x[0])
# x += sample(items, 4)
# print(x)
# print(randrange(0, 101, 2))
# names = ['ali', 'ahmed', 'bilal', 'wahaj', 'abdullah']
# print(choice(names))

# Exercise
# QUESTION 1

# cities = ['Karachi', 'Lahore', 'Quetta', 'Islamabad', 'Peshawar', 'Multan']
# random.shuffle(cities)
# print(cities)

# QUESTION 2
# import random
# students = ['bilal', 'ali', 'usman', 'zara', 'sana', 'salman']
# stu_names = students.copy()
# x = random.sample(stu_names, 2)
# print("Students who got scholarship : ",x[0], 'and', x[1])

# QUESTION 3
import random
dice1 = [1, 2, 3, 4, 5, 6]
dice2 = [1, 2, 3, 4, 5, 6]
def roll_dice1():
    return random.choice(dice1)
def roll_dice2():
    return random.choice(dice2)
player1_dice1 = roll_dice1()
player1_dice2 = roll_dice2()
player2_dice1 = roll_dice1()
player2_dice2 = roll_dice2()
player1_total = player1_dice1 + player1_dice2
player2_total = player2_dice1 + player2_dice2
print(f"Player 1 dice: {player1_dice1},{player1_dice2} (Total : {player1_total})")
print(f"Player 2 dice: {player2_dice1},{player2_dice2} (Total : {player2_total})")
if player1_total > player2_total:
    print("Player 1 is winner!")
elif player1_total < player2_total:
    print("Player 2 is winner!")
else:
    print("Match Tied!")


