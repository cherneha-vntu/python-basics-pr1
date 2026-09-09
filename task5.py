def sum_previous_current():
    previous = 0
    for current in range(11):
        total = previous + current
        print(f"Поточне: {current}, Попереднє: {previous}, Сума: {total}")
        previous = current

if __name__ == "__main__":
    sum_previous_current()
