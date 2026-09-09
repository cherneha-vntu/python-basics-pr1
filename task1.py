def swap_numbers(a, b):
    a, b = b, a
    return a, b

if __name__ == "__main__":
    try:
        a = int(input("Введіть перше ціле число (a): "))
        b = int(input("Введіть друге ціле число (b): "))
        print(f"До обміну: a={a}, b={b}")
        a, b = swap_numbers(a, b)
        print(f"Після обміну: a={a}, b={b}")
    except ValueError:
        print("Будь ласка, вводьте лише цілі числа.")
