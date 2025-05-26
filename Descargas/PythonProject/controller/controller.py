from model.coche import Coche
from view.view import View


class Controller:
    """Controlador: recibe eventos de la vista y actualiza el modelo"""

    def __init__(self):
        self.vista = View()
        self.coche = None

    def arrancar(self):
        """Pide datos y crea el objeto Coche"""
        marca, modelo = self.vista.pedir_datos_coche()
        self.coche = Coche(marca, modelo)
        self.ejecutar_menu()

    def ejecutar_menu(self):
        """Bucle principal que mantiene la app viva"""
        while True:
            opcion = self.vista.mostrar_menu()

            if opcion == "1":
                self._acelerar()
            elif opcion == "2":
                self._frenar()
            elif opcion == "3":
                self._avanzar()  # <-- Nueva funcionalidad
            elif opcion == "4":
                self._ver_estado()
            elif opcion == "5":
                self.vista.imprimir("Fin del programa.")
                break
            else:
                self.vista.imprimir("Opción no reconocida.")

    def _acelerar(self):
        if self.coche:
            valor = self.vista.pedir_entero("Incremento de velocidad: ")
            self.coche.acelerar(valor)
            self.vista.imprimir("Velocidad actualizada.")

    def _frenar(self):
        if self.coche:
            valor = self.vista.pedir_entero("Decremento de velocidad: ")
            self.coche.frenar(valor)
            self.vista.imprimir("Frenada aplicada.")

    def _avanzar(self):
        """Gestiona la opción de avanzar y muestra el acumulador"""
        if self.coche:
            metros = self.vista.pedir_entero("Metros a avanzar: ")
            self.coche.avanzar(metros)
            total = self.coche.get_recorrido()
            self.vista.imprimir(f"Avanzado: {metros}m | Total acumulado: {total}m")
        else:
            self.vista.imprimir("No hay coche inicializado.")

    def _ver_estado(self):
        if self.coche:
            self.vista.mostrar_estado(self.coche)
        else:
            self.vista.imprimir("No hay coche inicializado.")