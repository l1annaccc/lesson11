def calculator():
    """Функція калькулятора, яка виконує арифметичні операції над двома числами."""
    try:
        num1= float(input("Введіть перше число: "))
        num2 = float(input("Введіть друге число: "))
        operation = input("Введіть операцію (+, -, *, /): ")
        if operation == "+" :
            return num1 + num2
        elif operation == "-" :
            return num1 - num2
        elif operation == "*" :
            return num1 * num2
        elif operation == "/" :
            if num2 == 0:
                raise ZeroDivisionError("Ділення на нуль неможливе")
            return num1/num2
        else:
            raise ValueError("Невірна операція. Будь ласка, введіть одну з наступних операцій: +, -, *, /")
    except ValueError as ve:
        return f"Помилка: {ve}"
    except ZeroDivisionError as zde:
        return f"Помилка: {zde}"
    except UnknownOperationError as uoe:
        return f"Помилка: {uoe}"


class UnknownOperationError(Exception):
    """Власний виняток для невідомих операцій."""
    def __init__(self, operation):
        super().__init__(f"Невідома операція: {operation}")
        self.operation = operation


if __name__ == "__main__" :
    result = calculator()
    print(f"Результат: {result}")       