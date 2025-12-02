# задание 1

# def closest_num(number_list,target):
#     return sorted(number_list,key= lambda x: abs(x-target))
# target1 = 1000
# target2 = 27
# closest1 = closest_num([312,996,31,1991,],target1)
# closest2 = closest_num([20.18,5,4,103],target2)
# make_tuples1 = (target1, closest1)
# make_tuples2 = (target2, closest2)
# print(make_tuples1)
# print(make_tuples2)
#
# # задание 2
#
# players = ["ronaldo", "messi", "Kaka", "ibragimovich", "alykulov", "neuer"]
# mapped = list(map(lambda x: x.title(),players))
# print(mapped)
#
# clubs = ["barcelona", "juventus", "psg", "benfica", "orlando", "portu", "real madrid", "chelsea"]
# filtered = list(filter(lambda x: x.count("a"),clubs))
# print(filtered)


# задание 3

# def data(numbers=[1,2,3,4,5]):
#     while True:
#         try:
#             lenght = len(numbers)
#             max_lenght = lenght - 1
#             user = int(input(f"Choose index:(0-{max_lenght}) "))
#             print(f"Here is your choosed idex's num: {numbers[user]}")
#         except:
#             print(f"You're allowed to choose only within given nums:(0-{max_lenght})")
#
#         finally:
#             exit_or_no = input("Print 'yes' if u want to exit,if u wanna stay u can click 'enter' ").lower()
#             if exit_or_no == "yes":
#                 print("Good bye!")
#                 break
#             else:
#                 pass
# data((3,4,52,2,42,433,2,42,54,68,758))




#try:
# numbers = int(input('Введите число: '))
# print(numbers)
#except:
#     print(f"Введите только числа! ")
# #finally:
#     print('Проверка завершена! ')


# numbers = [2, 8, 9, 4, 5]
# num = list(map(lambda i: i ** 2, numbers))
# result = sorted(numbers, key = lambda a: abs(a-15), reverse=True)
#
# print(result)
# print(num)





# counter = 5
# while counter != 0:
#     print('GEEKS. Python, first mons, final test')
#     counter -= 1

# for i in range(1, 10+1):
#     if i > 7:
#         print(i)
#     else:
#         print(False)

# a = ["бишкек", "ош", "кара-балта", "бишкек 9мкр"]
#
# a.sort()
# a = [i.upper() for i in a]
#
# a = a[::-1]
# print(a)

# b = tuple(a[:3])
# print(b)



# g = 2018
# b = int(input('Напишите год: '))
#
# if (b - g) > 5:
#     print('больше 5 лет')
# elif (b - g) in range(1, 5 + 1):
#     print('меньше 5 лет')
# else:
#     pass