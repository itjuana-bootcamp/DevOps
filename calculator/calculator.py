def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(base, exponent):
    return base ** exponent


def main():
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide, "5": power}
    print(
        "Calculadora\n"
        "1. Sumar\n"
        "2. Restar\n"
        "3. Multiplicar\n"
        "4. Dividir\n"
        "5. Potencia (base y exponente)\n"
        "0. Salir"
    )

    while True:
        choice = input("\nElige una opción > ").strip()
        if choice == "0":
            return

        operation = operations.get(choice)
        if operation is None:
            print("Opción inválida. Elige un número del 0 al 5.")
            continue

        try:
            first = float(input("Primer número > "))
            second = float(input("Segundo número > "))
            result = operation(first, second)
        except ValueError:
            print("Ingresa números válidos. Usa un punto para los decimales.")
        except ZeroDivisionError:
            if operation is power:
                print("No se puede elevar cero a un exponente negativo.")
            else:
                print("No se puede dividir entre cero.")
        except OverflowError:
            print("El resultado es demasiado grande.")
        else:
            print(f"Resultado = {result}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
