# fruits = ["mango","grapes","guava"]

# for fruit in fruits:
#     print(fruit)

# it = iter(fruits)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it,"no more"))
    # Write class Countdown with __init__(self, start)

    # Add __iter__ that returns self, and __next__ that returns the current number and counts down

    # Raise StopIteration at 0, then loop over Countdown(3) and print list(Countdown(3))

# class Countdown:
#     def __init__(self, start):
#         self.start = start

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.start <= 0:
#             raise StopIteration 

#         current = self.start
#         self.start -= 1
#         return current

# for num in Countdown(3):
#     print(num)

# print(list(Countdown(3))) 

# this si a casting 
# age = input("enter your number")

# new_age = int(age) - 1

# print(new_age)

# name = input("enter you name: ")

# print("hello " + name)

# print(1+ 2.54) # this implecity 
# print(1 + int(2.99)) # this is the explicity
# name = "priyangan"

# print(name.replace("priyangan", "Aysha"))
# print('y' in name) # True

# aloo = 99.5
# palak = 23.75
# kaddu = 16.15

# product = aloo + palak + kaddu
# print(product)

# i = 5
# while  i >= 0:
#    print(i * "*")
#    i -= 1

import random

# def play_game():
#     luckey_num = random.randint(1, 50)

#     while True: 
#        user = int(input("enter your luckey num: "))

#        if user == luckey_num:
#            print("you win")
#            break
#        elif user > luckey_num:
#             print("to high")
#        else:
#            print("to low")

#     print("you are luckey person")
# play_game()           

       
class play_game():

    user = int(input("enter you number: "))

    if(user ==  ):
         

