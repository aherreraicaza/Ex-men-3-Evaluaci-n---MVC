class View:
    """Gestiona la interacción con el usuario por consola"""

    def mostrar_menu(self):
        print("\n--- MENÚ COCHE ---")
        print("1. Acelerar")
        print("2. Frenar")
        print("3. Avanzar (metros)")
        print("4. Cargar gasolina (litros)")
        print("5. Ver estado")
        print("6. Salir")
        return input("Opción: ")

    def pedir_datos_coche(self):
        print("\nConfiguración inicial")
        marca = input("Marca: ")
        modelo = input("Modelo: ")
        return marca, modelo

    def pedir_entero(self, mensaje):
        try:
            return int(input(mensaje))
        except ValueError:
            print("Introduce un número correcto.")
            return 0

    def imprimir(self, texto):
        print(texto)

    def mostrar_estado(self, coche):
        print(f"\n>>> {coche}")