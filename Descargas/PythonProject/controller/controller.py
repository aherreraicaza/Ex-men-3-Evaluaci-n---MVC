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
                self._avanzar()
            elif opcion == "4":
                self._cargar_gasolina()
            elif opcion == "5":
                self._ver_estado()
            elif opcion == "6":
                self.vista.imprimir("Fin del programa.")
                break
            else:
                self.vista.imprimir("Opción no reconocida.")

    def _acelerar(self):
        """Gestiona la acción de acelerar el coche"""
        if self.coche:
            valor = self.vista.pedir_entero("Incremento de velocidad: ")
            self.coche.acelerar(valor)
            self.vista.imprimir("Velocidad actualizada.")

    def _frenar(self):
        """Gestiona la acción de frenar el coche"""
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
            self.vista.imprimir(f"Avanzado: {metros}m | Total acumulado: {total}m | Gasolina: {self.coche.gasolina:.1f}L")
        else:
            self.vista.imprimir("No hay coche inicializado.")

    def _cargar_gasolina(self):
        """Gestiona la carga de gasolina en el depósito"""
        if self.coche:
            litros = self.vista.pedir_entero("Litros a cargar: ")
            self.coche.cargar_gasolina(litros)
            self.vista.imprimir(f"Gasolina cargada: {litros}L | Total en depósito: {self.coche.gasolina:.1f}L")
        else:
            self.vista.imprimir("No hay coche inicializado.")

    def _ver_estado(self):
        """Muestra el estado actual del coche"""
        if self.coche:
            self.vista.mostrar_estado(self.coche)
        else:
            self.vista.imprimir("No hay coche inicializado.")