import random
import time
import os

# Цвета ANSI
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Запрашиваем количество цифр
while True:
    try:
        length = int(input("Сколько цифр запоминать? "))
        if length > 0:
            break
        else:
            print("Введите положительное число.")
    except ValueError:
        print("Введите целое число.")

# Запрашиваем время показа
while True:
    try:
        display_time = float(input("Сколько секунд показывать число? "))
        if display_time > 0:
            break
        else:
            print("Введите положительное число.")
    except ValueError:
        print("Введите число (можно с десятичной точкой).")

while True:
    # Генерируем случайное число нужной длины
    min_val = 10**(length - 1)
    max_val = 10**length - 1
    number = str(random.randint(min_val, max_val))

    # Показываем число
    print("Запомни это число:")
    print(number)
    time.sleep(display_time)  # Время показа

    # Очищаем экран
    clear_screen()

    # Просим ввести по памяти
    guess = input("Введи число: ")

    # Формируем строку с цветами
    colored_result = ""
    for i in range(length):
        if i < len(guess) and guess[i] == number[i]:
            colored_result += GREEN + number[i] + RESET
        else:
            colored_result += RED + number[i] + RESET

    # Показываем результат
    print("Правильный ответ (зелёные — правильно, красные — ошибка):")
    print(colored_result + "\n")

    # Ждём нажатия Enter
    input("Нажмите Enter для продолжения...")
    clear_screen()
