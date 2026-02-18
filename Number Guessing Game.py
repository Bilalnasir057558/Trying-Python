# import random
# def number_guessing_game():
#     print('\t\t\t----WELCOME TO THE NUMBER GUESSING GAME----')
#     print('\t\t---YOU HAVE TO CHOOSE A NUMBER BETWEEN 1 AND 100---')
#     secret_no = random.randint(1, 100)
#     attempts = 7
#     for i in range(attempts):
#         x = int(input(f'\nAttempt {i + 1}/{attempts}: Guess the secret number : '))
#         if 0 < x <= 100:
#             if x == secret_no:
#                 print(f'You have found the number!'
#                         f'\nGood Job!')
#                 break
#             elif x < secret_no:
#                 print('Your guess is low!')
#
#             elif x > secret_no:
#                 print('Your guess is high!')
#
#         else:
#             print('Invalid number!')
#             continue
#     else:
#         print('\nYou do not have enough attempts left!'
#                 '\nYou failed to guess the number.')
#         print(f'\t\t----The secret number is {secret_no}.----')
# number_guessing_game()