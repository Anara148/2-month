# 1
def calculate_discount(hw, test, visits):
    # 1) скидка 3000
    if 70 <= hw <= 80 and test > 80:
        discount = 3000

    # 2) скидка 2500 (если посещений 8)
    elif 70 <= hw <= 80 and test > 60 and visits == 8:
        discount = 2500

    # 3) скидка 2000 (70–80 ДЗ, тест >60)
    elif 70 <= hw <= 80 and test > 60:
        discount = 2000

    # 4) скидка 2000 (50–60 ДЗ, тест >80)
    elif 50 <= hw <= 60 and test > 80:
        discount = 2000

    # 5) скидка 2000 (если посещений 6)
    elif 50 <= hw <= 60 and test > 60 and visits == 6:
        discount = 2000

    # 6) скидка 1000
    elif 50 <= hw <= 60 and test > 60:
        discount = 1000
    else:
        discount = 0

    print(f"Дз: {hw}, тест: {test}, посещения: {visits}, скидка: {discount}")


calculate_discount(75, 81, 8)
calculate_discount(72, 61, 8)
calculate_discount(72, 62, 5)
calculate_discount(55, 81, 5)
calculate_discount(55, 64, 6)
calculate_discount(55, 65, 4)



# 2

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



