import unittest
from console_library import ConsoleLibrary


class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    RESET = '\033[0m'


class TestConsoleLibrary(unittest.TestCase):

    def setUp(self):
        print(f"\n{Colors.CYAN}Запуск теста...{Colors.RESET}")

    def tearDown(self):
        print(f"{Colors.GREEN}Тест завершен{Colors.RESET}")

    def test_calculator_add(self):
        result = ConsoleLibrary.calculator("2+2")
        print(f"Проверка: 2+2 = {result}")
        self.assertEqual(result, 4)

    def test_calculator_sub(self):
        result = ConsoleLibrary.calculator("5-3")
        print(f"Проверка: 5-3 = {result}")
        self.assertEqual(result, 2)

    def test_check_positive(self):
        result = ConsoleLibrary.check_number(10)
        print(f"Проверка числа 10 -> {result}")
        self.assertEqual(result, "Число положительное")

    def test_check_negative(self):
        result = ConsoleLibrary.check_number(-5)
        print(f"Проверка числа -5 -> {result}")
        self.assertEqual(result, "Число отрицательное")

    def test_check_zero(self):
        result = ConsoleLibrary.check_number(0)
        print(f"Проверка числа 0 -> {result}")
        self.assertEqual(result, "Число равно нулю")

    def test_word_count(self):
        result = ConsoleLibrary.count_words("Привет как дела")
        print(f"Количество слов: {result}")
        self.assertEqual(result, 3)

    def test_invalid_expression(self):
        print("Проверка обработки ошибки...")
        with self.assertRaises(ValueError):
            ConsoleLibrary.calculator("2+abc")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestConsoleLibrary)
    runner = unittest.TextTestRunner(verbosity=2)

    result = runner.run(suite)

