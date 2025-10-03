"llamar a las funciones creadas en la clase matematicas.py"


class Main:
    # que es un constructor de clases
    # existen dos tipos de constructores losque mando con valor y los vacios
    def __init__(self):
        self.value = "curso de python POO"

    def operaciones(self, a, b):
        from src.model.Matematicas import Matematicas

        print(f"Suma: {Matematicas.fun_sumar(a, b)}")
        print(f"Resta: {Matematicas.fun_restar(a, b)}")
        print(f"Multiplicacion: {Matematicas.fun_multiplicar(a, b)}")
        print(f"Division: {Matematicas.fun_dividir(a, b)}")
# ejecutar la clase main
    if __name__ == "__main__":
        main = Main()
        print("=" * 50)
        print(f"uniminuto {main.value}")
        print("=" * 50)
    # solicitar numeros al usuario
    try:
        a = float(input("Ingrese el primer numero: "))
        b = float(input("Ingrese el segundo numero: "))

        print("\n" + "=" * 40)
        print(f"Operaciones con los numeros {a} y {b}")
        print("\n" + "=" * 40)

        # ejecutar las operaciones
        main.operaciones(a, b)

    except ValueError:
        print("Error: por favor ingrese un numero valido...")
        print("\nEjecucutando con valores ejemplo (10 y 5)")
        print("=" * 40)
        main.operaciones(10, 5)
