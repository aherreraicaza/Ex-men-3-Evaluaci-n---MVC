class View:
    """Gestiona la interfaz de usuario"""

    def mostrar_menu(self):
        """Muestra el menú y devuelve la opción"""
        print("\n=== MENÚ ===")
        print("1. Acelerar")
        print("2. Frenar")
        print("3. Avanzar (metros)")
        print("4. Ver estado")
        print("5. Salir")
        return input("Opción: ")

    def pedir_datos_coche(self):
        """Pide marca y modelo"""
        marca = input("Marca: ")
        modelo = input("Modelo: ")
        return marca, modelo

    def pedir_numero(self, mensaje):
        """Pide un número entero"""
        return int(input(mensaje))

    def mostrar_mensaje(self, texto):
        """Muestra un mensaje"""
        print(texto)

    def mostrar_estado(self, coche):
        """Muestra el estado del coche"""
        print(f"\n{coche}")