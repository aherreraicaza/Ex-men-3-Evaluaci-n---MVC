class Coche:
    """Clase que representa un coche"""

    def __init__(self, marca, modelo):
        """Inicializa el coche"""
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0
        self.km_recorridos = 0

    def acelerar(self, incremento):
        """Acelera el coche"""
        self.velocidad += incremento

    def frenar(self, decremento):
        """Frena el coche"""
        self.velocidad -= decremento
        if self.velocidad < 0:
            self.velocidad = 0

    def avanzar(self, metros):
        """Suma metros al contador de kilómetros"""
        if metros > 0:
            self.km_recorridos += metros

    def get_km_recorridos(self):
        """Devuelve los kilómetros recorridos"""
        return self.km_recorridos

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.velocidad} km/h - {self.km_recorridos} m"