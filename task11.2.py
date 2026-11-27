def file_average(filename):
    try:
        with open(filename, 'r') as file:
            numbers = [float(line.strip()) for line in file if line.strip()]
            if not numbers:
                raise ValueError("Файл порожній або не містить чисел")
            return sum(numbers) / len(numbers)
    except FileNotFoundError:
        return f"Помилка: Файл '{filename}' не знайдено"
    except ValueError as ve:
        return f"Помилка: {ve}"
    average = sum(numbers) / len(numbers)
    return average


if __name__ == "__main__":
    """Можна ввести готовий файл з числами "numbers.txt" """
    filename = input("Введіть ім'я файлу: ")
    result = file_average(filename)
    print(f"Результат: {result}")
