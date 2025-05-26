class Coche:
    """Modelo que representa un coche y sus estados"""

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0
        self.recorrido = 0  # contador en metros

    def acelerar(self, incremento):
        """Aumenta la velocidad actual"""
        self.velocidad += incremento

    def frenar(self, decremento):
        """Baja la velocidad sin pasar de 0"""
        self.velocidad -= decremento
        if self.velocidad < 0:
            self.velocidad = 0

    def avanzar(self, metros):
        """Suma metros al contador de recorrido"""
        if metros > 0:
            self.recorrido += metros

    def get_recorrido(self):
        """Devuelve el total acumulado"""
        return self.recorrido

    def __str__(self):
        return f"{self.marca} {self.modelo} | Vel: {self.velocidad} km/h | Recorrido: {self.recorrido} m"