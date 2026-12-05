"""
Модуль автоматизированных тестов игры «Виселица».
Проверяет работу основных функций и дополнительных возможностей игры.
"""
import unittest
from unittest.mock import patch
import main

from main import (
    choose_word,
    display_word,
    display_hangman,
    is_letter_in_word,
    update_attempts,
    validate_letter,
    is_game_won,
    is_game_lost,
    ask_play_again
)

from words import WORDS

class TestHangman(unittest.TestCase):
    """Набор тестов основных функций игры."""

    def test_choose_word(self):
        """Проверяет, что выбирается слово из списка."""
        self.assertIn(choose_word(), WORDS)

    def test_display_word_hidden(self):
        """Проверяет отображение полностью скрытого слова."""
        self.assertEqual(display_word("арбуз", set()), "_ _ _ _ _")

    def test_display_word_partially_opened(self):
        """Проверяет отображение частично открытых букв."""
        self.assertEqual(display_word("арбуз", {"а", "у"}), "а _ _ у _")

    def test_display_word_fully_opened(self):
        """Проверяет отображение полностью открытого слова."""
        self.assertEqual(display_word("арбуз", {"а", "р", "б", "у", "з"}), "а р б у з")

    def test_letter_exists(self):
        """Проверяет наличие буквы в загаданном слове."""
        self.assertTrue(is_letter_in_word("арбуз", "а"))

    def test_letter_does_not_exist(self):
        """Проверяет отсутствие буквы в загаданном слове."""
        self.assertFalse(is_letter_in_word("арбуз", "к"))

    def test_correct_letter_does_not_reduce_attempts(self):
        """Проверяет, что за правильную букву попытки не уменьшаются."""
        self.assertEqual(update_attempts("арбуз", "а", 6), 6)

    def test_wrong_letter_reduces_attempts(self):
        """Проверяет уменьшение попыток за неправильную букву."""
        self.assertEqual(update_attempts("арбуз", "к", 6), 5)

    def test_validate_correct_letter(self):
        """Проверяет принятие корректной буквы."""
        self.assertEqual(validate_letter("а", set()), ("а", None))

    def test_validate_uppercase_letter(self):
        """Проверяет обработку заглавной буквы и пробелов."""
        self.assertEqual(validate_letter(" А ", set()), ("а", None))

    def test_validate_empty_input(self):
        """Проверяет отклонение пустого ввода."""
        letter, error = validate_letter("", set())

        self.assertIsNone(letter)
        self.assertIsNotNone(error)

    def test_validate_multiple_characters(self):
        """Проверяет отклонение нескольких символов."""
        letter, error = validate_letter("аб", set())

        self.assertIsNone(letter)
        self.assertIsNotNone(error)

    def test_validate_non_russian_character(self):
        """Проверяет отклонение цифры и латинской буквы."""
        for value in ["5", "a"]:
            with self.subTest(value=value):
                letter, error = validate_letter(value, set())

                self.assertIsNone(letter)
                self.assertIsNotNone(error)

    def test_validate_repeated_letter(self):
        """Проверяет отклонение уже использованной буквы."""
        letter, error = validate_letter("а", {"а"})

        self.assertIsNone(letter)
        self.assertIsNotNone(error)

    def test_game_won(self):
        """Проверяет определение победы."""
        self.assertTrue(
            is_game_won("арбуз", {"а", "р", "б", "у", "з"})
        )

    def test_game_not_won(self):
        """Проверяет отсутствие победы, если остались закрытые буквы."""
        self.assertFalse(
            is_game_won("арбуз", {"а", "р", "б", "у"})
        )

    def test_game_lost(self):
        """Проверяет определение поражения при нуле попыток."""
        self.assertTrue(is_game_lost(0))

    def test_game_not_lost(self):
        """Проверяет, что игрок ещё не проиграл при наличии попыток."""
        self.assertFalse(is_game_lost(3))

    def test_display_hangman_all_stages(self):
        """Проверяет правильное отображение всех семи стадий виселицы."""
        expected_stages = {
            6: "  +---+\n  |   |\n      |\n      |\n      |\n=========",

            5: "  +---+\n  |   |\n  O   |\n      |\n      |\n=========",

            4: "  +---+\n  |   |\n  O   |\n  |   |\n      |\n=========",

            3: "  +---+\n  |   |\n  O   |\n /|   |\n      |\n=========",

            2: "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n=========",

            1: "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n=========",

            0: "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n========="
        }

        for attempts, expected_image in expected_stages.items():
            with self.subTest(remaining_attempts=attempts):
                self.assertEqual(
                    display_hangman(attempts),
                    expected_image
                )

    def test_ask_play_again_yes(self):
        """Проверяет принятие положительных ответов."""
        for answer in ["д", "да", "Д", " ДА "]:
            with self.subTest(answer=answer):
                with patch("builtins.input", return_value=answer):
                    self.assertTrue(ask_play_again())

    def test_ask_play_again_no(self):
        """Проверяет принятие отрицательных ответов."""
        for answer in ["н", "нет", "Н", " НЕТ "]:
            with self.subTest(answer=answer):
                with patch("builtins.input", return_value=answer):
                    self.assertFalse(ask_play_again())

    def test_ask_play_again_invalid_then_valid(self):
        """Проверяет повторный запрос после некорректного ответа."""
        with patch(
            "builtins.input",
            side_effect=["может быть", "д"]
        ) as mocked_input:
            result = ask_play_again()

        self.assertTrue(result)
        self.assertEqual(mocked_input.call_count, 2)

    def test_main_restarts_game_after_yes_and_stops_after_no(self):
        """Проверяет повторный запуск партии и завершение игры."""
        with patch("main.play_game") as mocked_play_game, \
             patch(
                 "main.ask_play_again",
                 side_effect=[True, False]
             ) as mocked_ask_play_again, \
             patch("builtins.print"):

            main.main()

        self.assertEqual(mocked_play_game.call_count, 2)
        self.assertEqual(mocked_ask_play_again.call_count, 2)

 
if __name__ == "__main__":
    unittest.main()
