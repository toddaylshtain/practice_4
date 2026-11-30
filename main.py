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
    return [[random.randint(-100, 100) for _ in range(cols)] for _ in range(rows)]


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


def func_6(matrix):
    print("\n[Функция 6] Сумма элементов каждой строки и каждого столбца:")
    for i, row in enumerate(matrix):
        print(f"Строка {i}: {sum(row)}")

    cols = len(matrix[0])
    for j in range(cols):
        col_sum = sum(matrix[i][j] for i in range(len(matrix)))
        print(f"Столбец {j}: {col_sum}")


def func_19(matrix):
    print("\n[Функция 19] Поменять местами первый и последний столбец:")
    if len(matrix[0]) < 2:
        print("В массиве всего один столбец — менять нечего.")
        return
    for row in matrix:
        row[0], row[-1] = row[-1], row[0]
    print("Первый и последний столбцы поменялись местами:")
    view_array(matrix)


def func_23(matrix):
    print("\n[Функция 23] Сумма элементов на главной диагонали:")
    diag_len = min(len(matrix), len(matrix[0]))
    diag_elements = [matrix[i][i] for i in range(diag_len)]
    print(f"Элементы главной диагонали: {diag_elements}")
    print(f"Сумма: {sum(diag_elements)}")


def func_29(matrix):
    print("\n[Функция 29] Замена элементов, меньших суммы первой строки:")
    first_row_sum = sum(matrix[0])
    print(f"Сумма элементов первой строки: {first_row_sum}")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < first_row_sum:
                matrix[i][j] = first_row_sum
    print("Обновлённый массив:")
    view_array(matrix)


def func_31(matrix):
    print("\n[Функция 31] Сумма положительных элементов в строках без нулей:")
    total = 0
    for i, row in enumerate(matrix):
        if 0 not in row:
            pos_sum = sum(x for x in row if x > 0)
            print(f"Строка {i} (без нулей): сумма положительных = {pos_sum}")
            total += pos_sum
        else:
            print(f"Строка {i} содержит 0 — пропускаем.")
    print(f"Общая сумма: {total}")


def functions_menu(matrix):
    if matrix is None:
        print("Массив ещё не создан! Сначала выполните пункты 1 и 2.")
        return

    while True:
        print("\n--- Выполнение функций (Вариант 1) ---")
        print("а. [№6] Вычислить сумму элементов каждого столбца и строки")
        print("б. [№19] Поменять местами первый и последний столбец")
        print("в. [№23] Найти сумму элементов на главной диагонали")
        print("г. [№29] Заменить элементы, меньшие суммы 1-й строки, на эту сумму")
        print("д. [№31] Сумма положительных элементов в строках без нулей")
        print("е. Назад")

        choice = input("Выберите пункт (а-е): ").strip().lower()

        if choice in ("а", "a"):
            func_6(matrix)
        elif choice in ("б", "b"):
            func_19(matrix)
        elif choice in ("в", "v"):
            func_23(matrix)
        elif choice in ("г", "g"):
            func_29(matrix)
        elif choice in ("д", "d"):
            func_31(matrix)
        elif choice in ("е", "e"):
            break
        else:
            print("Некорректный ввод. Введите букву от а до е.")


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
            functions_menu(matrix)
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
    