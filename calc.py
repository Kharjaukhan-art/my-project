# multiply_function.py

def multiply(a, b):
    """Екі санды көбейтетін функция"""
    return a * b

def get_number(prompt):
    """
    Пайдаланушыдан сан сұрайтын функция.
    Қате енгізуді тексереді.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Қате! Сан енгізіңіз.")

def main():
    print("Сандарды көбейту бағдарламасына қош келдіңіз!\n")

    # Пайдаланушыдан сандарды алу
    num1 = get_number("Бірінші сан: ")
    num2 = get_number("Екінші сан: ")

    # Көбейту функциясын шақыру
    result = multiply(num1, num2)

    # Нәтижені шығару
    print(f"\nНәтиже: {num1} × {num2} = {result}")

if __name__ == "__main__":
    main()

