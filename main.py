"""
Основной модуль игры «Виселица».

Содержит функции выбора слова, его отображения,
проверки введённых букв и управления игровым процессом.
"""

import random
from words import WORDS

## Алфавит, допустимый для ввода в игре.
RUSSIAN_ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
## Начальное количество попыток игрока.
MAX_ATTEMPTS = 6

def choose_word():
    """
    Выбирает случайное слово из списка WORDS.

    @return Случайно выбранное слово (str).
    """
    return random.choice(WORDS)

def display_word(secret_word, guessed_letters):
    """
    Формирует отображение загаданного слова.

    Угаданные буквы показываются, остальные заменяются
    символом подчёркивания.

    @param secret_word Загаданное слово (str).
    @param guessed_letters Множество введённых букв (set).
    @return Строка со скрытыми и открытыми буквами (str).
    """
    displayed_word = []

    for letter in secret_word:
        if letter in guessed_letters:
            displayed_word.append(letter)
        else:
            displayed_word.append("_")

    return " ".join(displayed_word)

def display_hangman(remaining_attempts):
    """
    Возвращает ASCII-изображение виселицы
    в зависимости от количества оставшихся попыток.

    @param remaining_attempts Количество оставшихся попыток (int).
    @return Текущее изображение виселицы (str).
    """
    stages = [
        # 6 попыток — пустая виселица
        r"""  +---+
  |   |
      |
      |
      |
=========""",

        # 5 попыток — появилась голова
        r"""  +---+
  |   |
  O   |
      |
      |
=========""",

        # 4 попытки — появилось туловище
        r"""  +---+
  |   |
  O   |
  |   |
      |
=========""",

        # 3 попытки — появилась первая рука
        r"""  +---+
  |   |
  O   |
 /|   |
      |
=========""",

        # 2 попытки — появилась вторая рука
        r"""  +---+
  |   |
  O   |
 /|\  |
      |
=========""",

        # 1 попытка — появилась первая нога
        r"""  +---+
  |   |
  O   |
 /|\  |
 /    |
=========""",

        # 0 попыток — человечек полностью нарисован
        r"""  +---+
  |   |
  O   |
 /|\  |
 / \  |
========="""
    ]

    mistakes = MAX_ATTEMPTS - remaining_attempts

    return stages[mistakes]

def is_letter_in_word(secret_word, letter):
    """
    Проверяет наличие введённой буквы в загаданном слове.

    @param secret_word Загаданное слово (str).
    @param letter Проверяемая буква (str).
    @return True, если буква есть в слове, иначе False (bool).
    """
    return letter in secret_word

def update_attempts(secret_word, letter, remaining_attempts):
    """
    Обновляет количество оставшихся попыток.

    Если введённой буквы нет в загаданном слове,
    количество попыток уменьшается на единицу.

    @param secret_word Загаданное слово (str).
    @param letter Введённая буква (str).
    @param remaining_attempts Текущее количество попыток (int).
    @return Обновлённое количество оставшихся попыток (int).
    """
    if not is_letter_in_word(secret_word, letter):
        remaining_attempts -= 1

    return remaining_attempts


def validate_letter(user_input, guessed_letters):
    """
    Проверяет корректность введённой пользователем буквы.

    Проверяет, что введена ровно одна буква русского алфавита
    и что эта буква ещё не использовалась.

    @param user_input Строка, введённая пользователем (str).
    @param guessed_letters Множество ранее введённых букв (set).
    @return Кортеж из двух значений: буква и сообщение об ошибке (tuple).
            При корректном вводе возвращается (буква, None).
            При некорректном вводе возвращается (None, сообщение).
    """
    letter = user_input.strip().lower()

    if not letter:
        return None, "Вы ничего не ввели. Введите одну букву."

    if len(letter) != 1:
        return None, "Введите ровно одну букву."

    if letter not in RUSSIAN_ALPHABET:
        return None, "Можно вводить только буквы русского алфавита."

    if letter in guessed_letters:
        return None, f"Букву «{letter}» вы уже вводили."

    return letter, None

def is_game_won(secret_word, guessed_letters):
    """
    Проверяет, угадал ли игрок все буквы загаданного слова.

    @param secret_word Загаданное слово (str).
    @param guessed_letters Множество введённых игроком букв (set).
    @return True, если все буквы слова угаданы, иначе False (bool).
    """
    return all(letter in guessed_letters for letter in secret_word)


def is_game_lost(remaining_attempts):
    """
    Проверяет, закончились ли у игрока попытки.

    @param remaining_attempts Количество оставшихся попыток (int).
    @return True, если попыток не осталось, иначе False (bool).
    """
    return remaining_attempts <= 0


def play_game():
    """
    Запускает одну партию игры «Виселица».

    Управляет игровым процессом: принимает буквы,
    обновляет количество попыток и проверяет завершение игры.
    """
    secret_word = choose_word()
    guessed_letters = set()
    remaining_attempts = MAX_ATTEMPTS
    print("Добро пожаловать в игру «Виселица»!")
    print(display_hangman(remaining_attempts))
    print("Загаданное слово:", display_word(secret_word, guessed_letters))
    print(f"Количество попыток: {remaining_attempts}")

    while not is_game_won(secret_word, guessed_letters) and not is_game_lost(remaining_attempts):
        user_input = input("\nВведите букву: ")

        letter, error_message = validate_letter(user_input, guessed_letters)

        if error_message is not None:
            print(error_message)
            continue

        guessed_letters.add(letter)
        remaining_attempts = update_attempts(secret_word, letter, remaining_attempts)

        if is_letter_in_word(secret_word, letter):
            print(f"Есть такая буква: «{letter}»!")
        else:
            print(f"Буквы «{letter}» нет в загаданном слове.")

        print(display_hangman(remaining_attempts))
        print("Загаданное слово:", display_word(secret_word, guessed_letters))
        print(f"Осталось попыток: {remaining_attempts}")

    if is_game_won(secret_word, guessed_letters):
        print(f"\nПоздравляем! Вы угадали слово: {secret_word}")
    else:
        print(f"\nПопытки закончились. Вы проиграли!")
        print(f"Загаданное слово было: {secret_word}")

def ask_play_again():
    """
    Спрашивает игрока, хочет ли он сыграть ещё раз.

    @return True, если игрок хочет продолжить игру,
            False, если игрок хочет завершить игру (bool).
    """
    while True:
        answer = input("\nХотите сыграть ещё раз? (д/н): ").strip().lower()

        if answer == "д" or answer == "да" or answer == "yes":
            return True
        if answer == "н" or answer == "нет" or answer == "no":
            return False
        print("Некорректный ответ. Введите «д» (да) или «н» (нет).")

def main():
    """
    Запускает игру и позволяет игроку сыграть несколько партий.
    """
    while True:
        play_game()

        if not ask_play_again():
            print("\nСпасибо за игру!")
            break

if __name__ == "__main__":
    main()