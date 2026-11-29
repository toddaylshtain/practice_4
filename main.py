def input_array_size():
    while True:
        try:
            cols = int(input("Введите ширину массива (количество столбцов): "))
            rows = int(input("Введите высоту массива (количество строк): "))
            if cols > 0 and rows > 0:
                return rows, cols
            print("Ошибка: размеры должны быть положительными числами больше 0.")
        except ValueError:
            print("Ошибка: введите целые числа.")


def main():
    rows = None
    cols = None
    matrix = None

    while True:
        print("\n--- Главное меню ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            rows, cols = input_array_size()
            matrix = None
            print(f"Размер массива задан: {rows} строк, {cols} столбцов.")
        elif choice in ("2", "3", "4"):
            print("Раздел в разработке")
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()