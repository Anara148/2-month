# Списки - list, кортежи - tuple, Индексы и срезы. Встроенные функции к наборам элементов.
# Списковое включение List comprehension [object cycle condition].

# number = 5
# for i in range(1, 10+1):
#     multiplication = i * 5
#     print(f"5 * {i} = {multiplication}")




# tuple
# numbers = (1, 2, 3, 4, 5)
# numbers = list(numbers)
# print(numbers.count(2))
# print(numbers.index(2))
# print(numbers)
# print(numbers[0])
# print(numbers[:3])
# print(type(numbers))



# cities = ['tokmok', ' karakol', 'bishkek', 'kemin']
# print(cities)
# cities_edited = [city.title() for city in cities if 'o' in city]
# print(cities_edited)



# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print("Количество элементов:", len(numbers))
# print("Сумма элементов:", sum(numbers))
# print("Минимум:", min(numbers))
# print("Максимум:", max(numbers))




# delete
# numbers = [1, 2, 3, 4, 5]
# print(numbers)
# numbers.pop(-1) # изменяется только по индексу
# numbers.remove(2) # изменяется только по сходству например если в списке есть число 2 то мы пишем 2 так как хотим его изменить
# del numbers[:2] # можно написать del  и изменить по индексу
# numbers.clear() очищяет вес список
# print(numbers)


# edit
# numbers[2] = 9
# numbers[1] = 8
# numbers[-2:] = [1, 2]
#
# numbers.reverse()
# numbers.sort()
# print(numbers)



# #add
# numbers.append(6)
# numbers.insert(3, [])
# numbers.extend([7, 8, 9, 10, "python"])
# numbers += [11, 12, 13, 14, 15]
# print(numbers)


# срезы [start:stop:step]
# print( numbers[1:4:1])
# print(numbers[1:4])
# print(numbers[::2])
# print(numbers[::-1])
# print('geeks'[::1])
# print(numbers[-2:])
# print(numbers[:2])


#индексы
# print('geeks' [0])
# print(numbers[0])
# print(numbers[2])
# print(numbers[-1])
