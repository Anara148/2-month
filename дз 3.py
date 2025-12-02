# russian_vowel = "АЕИОУЫЭЮЯаеиоуыэюя"
# russian_consonant = "БВГДЖЗЙКЛМНПРСТЦЧШЩЧЪЬФбвгджзйклмнпрстцчшщчъьф"
# english_consonant = "BCDFGHJKLMNPQRSTVWXZbcdfghjklmnpqrstvwxz"
# english_vowel = "AEIOUYaeiouy"
# while True:
#     word = input("Введите любое слово или нажмите на букву 'Q': ")
#     if word == 'Q':
#         break
#     else:
#         vowel = 0
#         consonant = 0
#
#         for letters in word:
#             if letters in russian_vowel or letters in english_vowel:
#                 vowel += 1
#             elif letters in russian_consonant or letters in english_consonant:
#                 consonant += 1
#
#         vowel_percent = round((vowel/ len(word)) * 100, 2)
#         consonant_percent = round((consonant / len(word)) * 100, 2)
#         print(f"{word}")
#         print(f"длина: {len(word)} ")
#         print(f"гласные: {vowel}")
#         print(f"согласные: {consonant}")
#         print(f"Гласные/Согласные: {vowel_percent}% / {consonant_percent}%")

#
# r_alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
# e_alphabet = "ABCDIFGHIJKLMNOPQRSTUVWXYZabcdifghijklmnopqrstuvwxyz"
# layout = {}
#
# while True:
#     word = input("Введите любое слово или нажмите на букву 'Q': ").lower()
#     if word == 'Q':
#        break
#
#     for r, e in(r_alphabet, e_alphabet):
#
#
#      result = zip(r_alphabet, e_alphabet)
#
#     print(f"{word}")
#     print(dict(result))


# создаём словарь соответствия клавиш
eng = "qwertyuiop[]asdfghjkl;'zxcvbnm,./"
rus = "йцукенгшщзхъфывапролджэячсмитьбю."

# в словаре будут обе раскладки: eng->rus и rus->eng
layout = {}

for e, r in zip(eng, rus):
    layout[e] = r
    layout[r] = e

# добавим также прописные буквы
for e, r in zip(eng.upper(), rus.upper()):
    layout[e] = r.lower()
    layout[r] = e.lower()

while True:
    word = input("введите слово: (для выхода нажмите 'q') ")

    if word.lower() == 'q':
        print("программа завершена")
        break

    result = ""

    for i in word:
        if i in layout:
            result += layout[i]
        else:
            result += i  # символы, которых нет в раскладке, оставляем как есть

    print(result.lower())

















# def calculate_discount(hw_score, test_score, visits):
#     # 1. 3000 сома: ДЗ 70–80 и тест >80
#     if 70 <= hw_score <= 80 and test_score > 80:
#         return 3000
#
#     # 2. 2500 сома: ДЗ 70–80 и тест >60 и посещений >= 8
#     if 70 <= hw_score <= 80 and test_score > 60 and visits >= 8:
#         return 2500
#
#     # 3. 2000 сома: ДЗ 70–80 и тест >60
#     if 70 <= hw_score <= 80 and test_score > 60:
#         return 2000
#
#     # 4. 2000 сома: ДЗ 50–60 и тест >80
#     if 50 <= hw_score <= 60 and test_score > 80:
#         return 2000
#
#     # 5. 2000 сома: ДЗ 50–60 и тест >60 и посещений >= 6
#     if 50 <= hw_score <= 60 and test_score > 60 and visits >= 6:
#         return 2000
#
#     # 6. 1000 сома: ДЗ 50–60 и тест >60
#     if 50 <= hw_score <= 60 and test_score > 60:
#         return 1000

# def calculate_discount(hw, test, visits):
#
#      # 1) скидка 3000
#     if 70 <= hw <= 80 and test > 80:
#         discount = 3000
#
#     # 2) скидка 2500 (если посещений 8 и больше)
#     elif 70 <= hw <= 80 and test > 60 and visits == 8:
#         discount = 2500
#
#     # 3) скидка 2000 (70–80 ДЗ, тест >60)
#     elif 70 <= hw <= 80 and test > 60:
#         discount = 2000
#
#     # 4) скидка 2000 (50–60 ДЗ, тест >80)
#     elif 50 <= hw <= 60 and test > 80:
#         discount = 2000
#
#     # 5) скидка 2000 (если посещений 6 и больше)
#     elif 50 <= hw <= 60 and test > 60 and visits == 6:
#         discount = 2000
#
#     # 6) скидка 1000
#     elif 50 <= hw <= 60 and test > 60:
#          discount = 1000
#     else:
#          discount =  0
#
#     print(f"Дз: {hw}, тест: {test}, посещения: {visits}, скидка: {discount}")
#
#
# calculate_discount(75, 81, 8)
# calculate_discount(72, 61, 8)
# calculate_discount(72, 62, 5)
# calculate_discount(55, 81, 5)
# calculate_discount(55, 64, 6)
# calculate_discount(55, 65, 4)
#






# data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')
#
# letters = []
# numbers = []
# # разделяем буквы и числа
#
# for x in data_tuple:
#     if type(x) == float or type(x) == int:
#         numbers.append(x)
#     else:
#         letters.append(x)
#
# numbers.remove(6.13)
# letters.append(True)
# numbers.insert(1, 2)
# numbers.sort()
# letters.reverse()
#
# letter1 = [x.upper() if x == 'g' else x for x in letters ]
# letter2 = [y.lower() if y == 'C' else y for y in letter1 ]
#
# number2 = [a ** 2 for a in numbers]
#
# letter3 = tuple(letter2)
# number1 = tuple(number2)
#
# print(letter3)
# print(number1)