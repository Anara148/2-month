# словари - dict {}, множества - set.
# {key: value



data = ("O!", "Megacom", "0705", "Beeline", "0550", "0770", "Katel", "0510", "Fonex", "0543")
designations = []
codes = []
for i in data:
    if i.isalpha():
        designations.append(i)
    elif i.isdigit():
        codes.append(i)
    else:
        designations.append(i)


operators = {}
x = 0
while x < len(designations):
    operators[designations[x]] = codes[x]
    x += 1

operators.pop("Katel")
operators.pop("Fonex")


for y in operators:
    operators[y] = {operators[y]}

operators['O!'].update(['0700', '0500'])
operators['Megacom'].update(['0999', '0555'])
operators['Beeline'].update(['0222', '0777'])

for key, value in operators.items():
    print(f"'{key}' - {value}" )