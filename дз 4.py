data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')

letters = []
numbers = []

for x in data_tuple:
    if type(x) == float or type(x) == int:
        numbers.append(x)
    else:
        letters.append(x)

numbers.remove(6.13)
letters.append(True)
numbers.insert(1, 2)
numbers.sort()
letters.reverse()

letter1 = [x.upper() if x == 'g' else x for x in letters ]
letter2 = [y.lower() if y == 'C' else y for y in letter1 ]

number2 = [a ** 2 for a in numbers]

letter3 = tuple(letter2)
number1 = tuple(number2)

print(letter3)
print(number1)