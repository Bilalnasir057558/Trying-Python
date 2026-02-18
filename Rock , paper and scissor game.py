# import random
# def game():
#     print('\t\t----Rock , Paper , Scissor Game----')
#     while True:
#         bot = random.choice(['rock', 'paper', 'scissor'])
#         user = input('Rock, Paper or Scissor ?  '.lower())
#         print(f'\tYou chose {user.title()}.')
#         print(f'\tThe computer chose {bot.title()}.')
#         if bot == user :
#             print('\t\tMatch tied!')
#             continue
#         elif (user == 'rock' and bot == 'scissor') or (user == 'scissor' and bot == 'paper')\
#                 or (user == 'paper' and bot == 'rock'):
#             print('\t\tYou win!')
#             break
#         else:
#             print('\t\tComputer wins! ')
#             break
# game()
