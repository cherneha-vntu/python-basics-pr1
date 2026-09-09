def remove_first_n_chars(text, n):
    if n < 0:
        return text
    return text[n:]

if __name__ == "__main__":
    text = input("Введіть рядок: ")
    try:
        n = int(input("Введіть кількість символів для видалення: "))
        result = remove_first_n_chars(text, n)
        print(f"Результат: '{result}'")
    except ValueError:
        print("Помилка: кількість символів має бути цілим числом.")
