
def leer_decimal(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingresa un valor numerico valido.")


def interpolar_y(x0, y0, x1, y1):
    if x1 - x0 == 0:
        print("No se puede calcular y: el denominador es cero.")
        return

    x = leer_decimal("\nIngresa el valor de x que conoces: ")

    if not min(x0, x1) <= x <= max(x0, x1):
        print("Error: el valor de x debe estar entre x0 y x1.")
        return

    y = y0 + ((x - x0) / (x1 - x0)) * (y1 - y0)

    print(f"\nResultado: y = {y:.4f}")


def interpolar_x(x0, y0, x1, y1):
    if y1 - y0 == 0:
        print("No se puede calcular x: el denominador es cero.")
        return

    y = leer_decimal("\nIngresa el valor de y que conoces: ")

    if not min(y0, y1) <= y <= max(y0, y1):
        print("Error: el valor de y debe estar entre y0 y y1.")
        return

    x = x0 + ((y - y0) / (y1 - y0)) * (x1 - x0)

    print(f"\nResultado: x = {x:.4f}")


def main():
    print("===== INTERPOLACION LINEAL =====")

    print("\nIngresa las dos mediciones:")

    x0 = leer_decimal("x0: ")
    y0 = leer_decimal("y0: ")
    x1 = leer_decimal("x1: ")
    y1 = leer_decimal("y1: ")

    print("\n¿Qué deseas calcular?")
    print("1. Calcular y")
    print("2. Calcular x")

    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        interpolar_y(x0, y0, x1, y1)

    elif opcion == "2":
        interpolar_x(x0, y0, x1, y1)

    else:
        print("Opcion no valida.")


if __name__ == "__main__":
    main()
