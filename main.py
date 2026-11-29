import random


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


def create_array_manual(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                try:
                    val = int(input(f"Введите элемент [{i}][{j}]: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")
        matrix.append(row)
    return matrix


def create_array_auto(rows, cols):
    return [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]


def create_array_menu(rows, cols, current_matrix):
    if rows is None or cols is None:
        print("Сначала задайте размер массива (пункт 1)!")
        return current_matrix

    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически (случайные числа от 0 до 100)")
        print("3. Назад")

        sub_choice = input("Выберите способ создания: ").strip()

        if sub_choice == "1":
            matrix = create_array_manual(rows, cols)
            print("Массив успешно заполнен вручную.")
            return matrix
        elif sub_choice == "2":
            matrix = create_array_auto(rows, cols)
            print("Массив успешно заполнен случайными числами.")
            return matrix
        elif sub_choice == "3":
            return current_matrix
        else:
            print("Некорректный ввод. Введите число от 1 до 3.")


def view_array(matrix):
    if matrix is None:
        print("Массив ещё не создан! Сначала выполните пункты 1 и 2.")
        return

    print("\n--- Текущий массив ---")
    for row in matrix:
        print(" ".join(f"{val:5d}" for val in row))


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
        elif choice == "2":
            matrix = create_array_menu(rows, cols, matrix)
        elif choice == "3":
            view_array(matrix)
        elif choice == "4":
            print("Раздел в разработке")
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
    