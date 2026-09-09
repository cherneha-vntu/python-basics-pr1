def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))

if __name__ == "__main__":
    try:
        n = int(input("Введіть натуральне число: "))
        if n > 0:
            print(f"Сума цифр числа {n} дорівнює {sum_of_digits(n)}")
        else:
            print("Число має бути натуральним (більше 0).")
    except ValueError:
        print("Будь ласка, введіть число.")
