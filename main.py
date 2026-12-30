"""Radar marítimo simulado: distancia, demora y barrido por sector.

Datos ficticios en millas náuticas respecto al buque propio (0, 0).
x = este, y = norte. La demora se mide desde el norte, en sentido horario.
"""
import math
from dataclasses import dataclass


@dataclass
class Blanco:
    nombre: str
    x: float  # millas al este
    y: float  # millas al norte

    @property
    def distancia(self):
        return math.hypot(self.x, self.y)

    @property
    def demora(self):
        """Demora verdadera en grados [0, 360): 0=norte, 90=este."""
        return math.degrees(math.atan2(self.x, self.y)) % 360

    @property
    def nivel(self):
        if self.distancia < 2:
            return "alerta"
        if self.distancia < 6:
            return "vigilar"
        return "lejano"


def diferencia_angular(a, b):
    """Menor diferencia entre dos demoras, en [0, 180]."""
    return abs((a - b + 180) % 360 - 180)


def barrido(blancos, alcance=12.0, centro=None, ancho=60.0):
    """Blancos detectados: dentro del alcance y, si se da centro, del sector."""
    if alcance <= 0:
        raise ValueError("el alcance debe ser positivo")
    detectados = [b for b in blancos if b.distancia <= alcance]
    if centro is not None:
        detectados = [b for b in detectados
                      if diferencia_angular(b.demora, centro) <= ancho / 2]
    return sorted(detectados, key=lambda b: b.distancia)


def demo():
    blancos = [Blanco("Buque Alfa", 3, 4), Blanco("Buque Bravo", -1, 1),
               Blanco("Buque Charlie", 10, -2), Blanco("Buque Delta", 20, 20)]
    print("Barrido completo, alcance 12 millas (ordenado por distancia):")
    for b in barrido(blancos):
        print(f"- {b.nombre}: {b.distancia:.2f} millas, demora "
              f"{b.demora:.0f}°, {b.nivel}")
    print("Sector centrado al norte (0°), ancho 90°:")
    for b in barrido(blancos, centro=0, ancho=90):
        print(f"- {b.nombre}: demora {b.demora:.0f}°")
    return blancos


if __name__ == "__main__":
    demo()
