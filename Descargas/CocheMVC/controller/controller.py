from model.coche import Coche
from view.view import View


class Controller:
    """Controlador de la aplicación"""

    def __init__(self):
        """Inicializa el controlador"""
        self.view = View()
        self.coche = None

    def crear_coche(self):
        """Crea un coche nuevo"""
        marca, modelo = self.view.pedir_datos_coche()
        self.coche = Coche(marca, modelo)

    def atender_acelerar(self):
        """Procesa la aceleración"""
        if self.coche:
            incremento = self.view.pedir_numero("Incremento: ")
            self.coche.acelerar(incremento)
            self.view.mostrar_mensaje("Acelerando...")
        else:
            self.view.mostrar_mensaje("Sin coche")

    def atender_frenar(self):
        """Procesa la frenada"""
        if self.coche:
            decremento = self.view.pedir_numero("Decremento: ")
            self.coche.frenar(decremento)
            self.view.mostrar_mensaje("Frenando...")
        else:
            self.view.mostrar_mensaje("Sin coche")

    def atender_avanzar(self):
        """Procesa el avance y actualiza km"""
        if self.coche:
            metros = self.view.pedir_numero("Metros a avanzar: ")
            self.coche.avanzar(metros)
            self.view.mostrar_mensaje(f"Avanzados {metros}m")
            self.view.mostrar_mensaje(f"Total: {self.coche.get_km_recorridos()}m")
        else:
            self.view.mostrar_mensaje("Sin coche")

    def atender_ver_estado(self):
        """Muestra el estado actual"""
        if self.coche:
            self.view.mostrar_estado(self.coche)
        else:
            self.view.mostrar_mensaje("Sin coche")

    def ejecutar(self):
        """Bucle principal"""
        self.crear_coche()

        while True:
            opcion = self.view.mostrar_menu()

            if opcion == "1":
                self.atender_acelerar()
            elif opcion == "2":
                self.atender_frenar()
            elif opcion == "3":
                self.atender_avanzar()
            elif opcion == "4":
                self.atender_ver_estado()
            elif opcion == "5":
                print("Bye!")
                break
            else:
                self.view.mostrar_mensaje("Opción incorrecta")