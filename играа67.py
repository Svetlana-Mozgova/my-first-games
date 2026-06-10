import random
secret = random.randint(1, 10)
print("=== ИГРА: УГАДАЙ ЧИСЛО ===")
print("Я загадал число от 1 до 10. У тебя есть 3 попытки!")

popitka1 = int(input("Попытка 1. Твой вариант: "))
if popitka1 == secret:
    print("🎉 Офигеть! Ты угадала с первого раза!")
    exit()
if popitka1 < secret:
    print("📈 Мало! Моё число больше.")
if popitka1 > secret:
    print("📉 Много! Моё число меньше.")

popitka2 = int(input("Попытка 2. Твой вариант: "))
if popitka2 == secret:
    print("🎉 Ура! Со второй попытки угадала!")
    exit()
if popitka2 < secret:
    print("📈 Мало! Моё число больше.")
if popitka2 > secret:
    print("📉 Много! Моё число меньше.")

popitka3 = int(input("Финальная попытка 3: "))
if popitka3 == secret:
    print("🎉 Фух, в последний момент угадала!")
else:
    print("😢 Попытки кончились... Было загадано число:", secret)
