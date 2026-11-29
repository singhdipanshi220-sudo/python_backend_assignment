# prices = [100,200,80]
# double = [p * 2 for p in prices if p > 5]
# print(double)

# marks = [72,35,88,29,60]
# tags = [ "pass" if m >= 40 else "fail" for m in marks]
# print(tags)

# • Start from report = {asha: 72, kabir: 35, meera: 88}

# • Build a dictionary of only the passed students, then one with 5 bonus marks for everyone

# • Build a dictionary that swaps keys and values

# report = {'asha': 72, 'kapir': 35, 'meera': 88}
# passed = {name :marks  for name,marks in report.items() if marks >= 40}
# print(passed)
# bonus = {name: marks + 5 for name,marks in report.items() }
# print(bonus)
# swap = {marks: name for name in report.item()}
# print(swap)

# report = {'asha': 72, 'kabir': 35, 'meera': 88}
# passed = {name: marks for name, marks in report.items() if marks >= 40}
# print(passed)
# bonus = {name: marks + 5 for name, marks in report.items()}
# print(bonus)
# swap = {marks: name for name, marks in report.items()}
# print(swap)


# def events(limit):
#     n = 0
#     while n <= limit:
#         yield n 
#         n += 2
# gen = events(6)

# print(next(gen))        

#     Write countdown(n) with a while loop that yields n and then lowers it

# • Call it with 3 and use next() three times

# • Print list(countdown(3))

# def countdown(n):

# def countdown(n):

#  while n > 0:
#   yield n
#  n -= 1
# count = countdown(3)

# print(next(count))
# print(next(count))
# print(next(count))

def my_numbers():
    yield 10
    yield 20
    yield 40
for num in my_numbers():
    print(num)
    