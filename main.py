from console_library import ConsoleLibrary


def main():

    while True:
        ConsoleLibrary.show_menu()

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            print(ConsoleLibrary.random_ascii_art())

        elif choice == "2":
            expression = input("Введите пример (например 2+2): ")

            try:
                result = ConsoleLibrary.calculator(expression)
                print("Результат:", result)
            except ValueError as e:
                print("Ошибка:", e)

        elif choice == "3":
            try:
                number = float(input("Введите число: "))
                result = ConsoleLibrary.check_number(number)
                print(result)
            except ValueError:
                print("Ошибка: нужно ввести число")

        elif choice == "4":
            sentence = input("Введите предложение: ")
            count = ConsoleLibrary.count_words(sentence)
            print("Количество слов:", count)

        elif choice == "5":
            print("Выход из программы")
            break

        else:
            print("Ошибка: неверный пункт меню")


if __name__ == "__main__":
    main()