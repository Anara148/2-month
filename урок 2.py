# Логический тип данных. Операторы: условные, сравнения, логические.
# data = []
# while True:
#     time = input('введите время суток: ').lower()
#     data.append()
#      if time == 'stop':
#       print('exit...')
#       break
#      if time in ['morning', 'утро']:
#         print('good morning')
#      elif time in ['day', 'день']:
#           print('good afternoon')
#      elif time == 'evening' or time == 'вечер':
#           print('good evening')
#      else:
#          print('hello (точное время суток не распознано)')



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


