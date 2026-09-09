def get_absolute_value(n):
    return n if n >= 0 else -n

if __name__ == "__main__":
    try:
        n = int(input("Введіть ціле число: "))
        print(f"Модуль числа {n} дорівнює {get_absolute_value(n)}")
    except ValueError:
        print("Помилка: введено не ціле число.")
