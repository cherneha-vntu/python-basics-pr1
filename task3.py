def get_day_of_week(day_number):
    days = {
        1: "Понеділок",
        2: "Вівторок",
        3: "Середа",
        4: "Четвер",
        5: "П'ятниця",
        6: "Субота",
        7: "Неділя"
    }
    return days.get(day_number, "Некоректний номер дня (має бути від 1 до 7)")

if __name__ == "__main__":
    try:
        day = int(input("Введіть номер дня тижня (1-7): "))
        print(f"День {day} - це {get_day_of_week(day)}")
    except ValueError:
        print("Помилка: введіть коректне число.")
