# дз 1
def password (user):
    symbol = sum(1  for x in user if not x.isalnum())
    if (
        len(user) >= 6
        and any(x.isdigit() for x in user)
        and any(x.isupper() for x in user)
        and any(x.islower() for x in user)
        and symbol == 2
    ):

        return True
    else:
        return False

user = input('Введите пароль: ')
print(password(user))



# дз 2
def num (numbers, target=0):
    close = numbers[0]
    minimum_diff = abs(numbers[0] - target)
    for num in numbers:
        difference = abs(num - target)
        if difference < minimum_diff:
            minimum_diff = difference
            close = num
    return close
print(num([1, 2, 3, 4, 5, 6, 7, 8], 10))