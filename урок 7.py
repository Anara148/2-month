# Lambda функции. Обработка исключений.

# def up_letter(word: str):
#      return word.title()
#
#
#
#
# def show_words(func, words):
#     for word in words:
#         print(func(word))
#
#
#
# words_list = ['pen', 'car', 'ball', 'red', 'blue', 'black', 'orange']
# print(words_list)
#
# map_words = list(map(lambda word: word.upper(), words_list))
# print(map_words)
# sorted_words = sorted(words_list, key=lambda word: word[1])
# print(sorted_words)
# filter_words = list(filter(lambda word: len(word) > 3, words_list))
# print(filter_words)
# show_words(lambda word: word.title(), words_list)
# show_words(up_letter, words_list)
# show_words(len, words_list)



# def def_f(n1, n2):
#     return n1 + n2
# print(def_f(2, 3))
#
#
# lambda_f = lambda  n1, n2: n1 + n2
# print(lambda_f(2, 3))



# try:
#     print(2 + 'dfgh')
# except Exception as error:
#     print(f'обнаружена ошибка! \n({error})')
# else:
#     print('ошибка не обнаружена! ')
# finally:
#     print('проверка завершена! ')