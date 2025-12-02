# data = ("O!", "Megacom", "0705", "Beeline", "0550", "0770", "Katel", "0510", "Fonex", "0543")
# designations = []
# codes = []
# for i in data:
#     if i.isalpha():
#         designations.append(i)
#     elif i.isdigit():
#         codes.append(i)
#     else:
#         designations.append(i)
#
#
# operators = {}
# x = 0
# while x < len(designations):
#     operators[designations[x]] = codes[x]
#     x += 1
#
# operators.pop("Katel")
# operators.pop("Fonex")
#
#
# for y in operators:
#     operators[y] = {operators[y]}
#
# operators['O!'].update(['0700', '0500'])
# operators['Megacom'].update(['0999', '0555'])
# operators['Beeline'].update(['0222', '0777'])
#
# for key, value in operators.items():
#     print(f"'{key}' - {value}" )

#
# numbers = {'1', '2', '2','3', '4', '4', '5'}
# numbers.add('10')
# numbers.remove('1')
# print(numbers)


# names = ["Ali", "Nurik", "Kanat"]
# ages = [17, 18, 19]
#
# x = zip(names, ages)
# print(dict(x))