# Practical Work 1: Basics of Python Programming

This project is a practical work for the "Object-Oriented Programming" course.

## Description

The main objective of this practice is to master the skills of developing simple programs in Python. It covers fundamental concepts such as variable manipulation, conditional operators, dictionary mapping, mathematical operations, and string slicing.

## Programs Included

### 1. Variable Swapping (`task1.py`)
In Python, swapping the values of two variables can be done in a single line using tuple unpacking: `a, b = b, a`, eliminating the need for a third temporary variable.

### 2. Absolute Value (`task2.py`)
Calculates the absolute value of a number. This is implemented using a ternary conditional operator: `return n if n >= 0 else -n`. (The built-in `abs(n)` function could also be used).

### 3. Weekday Dictionary (`task3.py`)
Determines the day of the week by its number. It utilizes a dictionary (`dict`) data structure. The `get()` method is used to elegantly handle situations where the user inputs a number that is not in the keys (e.g., not from 1 to 7).

### 4. Sum of Digits (`task4.py`)
Calculates the sum of the digits of a number. The natural number is converted to a string (so each digit can be iterated over), each character is converted back to an integer (`int`), and then all of them are summed using the built-in `sum()` function.

### 5. Sequence Sum (`task5.py`)
Calculates the sequence and the sum with the previous number. It uses a `for` loop with `range(11)`. To store the previous number, a separate variable `previous` is used, which is updated at the end of each iteration.

### 6. String Slicing (`task6.py`)
Removes characters from a string. It applies the "slicing" mechanism. The syntax `text[n:]` extracts the substring starting from the `n`-th index up to the end of the string.

## How to Compile and Run

Ensure you have Python 3 installed on your system. You can run any of the scripts directly from the terminal:

```bash
python3 task1.py
```

## Example Usage

**Task 1 (`task1.py`)**
```text
$ python3 task1.py
Введіть перше ціле число (a): 10
Введіть друге ціле число (b): 20
До обміну: a=10, b=20
Після обміну: a=20, b=10
```

![Task 1 execution demonstration](screenshot1.png)

**Task 2 (`task2.py`)**
```text
$ python3 task2.py
Введіть ціле число: -50
Модуль числа -50 дорівнює 50
```

![Task 2 execution demonstration](screenshot2.png)

**Task 3 (`task3.py`)**
```text
$ python3 task3.py
Введіть номер дня тижня (1-7): 5
День 5 - це П'ятниця
```

![Task 3 execution demonstration](screenshot3.png)

**Task 4 (`task4.py`)**
```text
$ python3 task4.py
Введіть натуральне число: 1234
Сума цифр числа 1234 дорівнює 10
```

![Task 4 execution demonstration](screenshot4.png)

**Task 5 (`task5.py`)**
```text
$ python3 task5.py
Поточне: 0, Попереднє: 0, Сума: 0
Поточне: 1, Попереднє: 0, Сума: 1
Поточне: 2, Попереднє: 1, Сума: 3
Поточне: 3, Попереднє: 2, Сума: 5
Поточне: 4, Попереднє: 3, Сума: 7
Поточне: 5, Попереднє: 4, Сума: 9
Поточне: 6, Попереднє: 5, Сума: 11
Поточне: 7, Попереднє: 6, Сума: 13
Поточне: 8, Попереднє: 7, Сума: 15
Поточне: 9, Попереднє: 8, Сума: 17
Поточне: 10, Попереднє: 9, Сума: 19
```

![Task 5 execution demonstration](screenshot5.png)

**Task 6 (`task6.py`)**
```text
$ python3 task6.py
Введіть рядок: Hello World
Введіть кількість символів для видалення: 5
Результат: ' World'
```

![Task 6 execution demonstration](screenshot6.png)

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.
