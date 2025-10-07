from abc import ABC, abstractmethod
import math

# -------------------------------
# PRINCIPIO OPEN/CLOSED
# -------------------------------
# -> "Abierto a extensión": puedo crear nuevas figuras.
# -> "Cerrado a modificación": no necesito cambiar el código existente.
# -------------------------------

# Clase abstracta que define el contrato para las figuras
class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

# -------------------------------
# Cada figura implementa su propia lógica de área.
# Si necesito más figuras, solo agrego una nueva clase.
# -------------------------------

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado
    
    def area(self):
        # El cuadrado sabe cómo calcular su propia área
        return self.lado ** 2

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    
    def area(self):
        # El círculo sabe cómo calcular su propia área
        return math.pi * (self.radio ** 2)

# Aquí agregamos una nueva figura sin modificar nada existente
class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        return (self.base * self.altura) / 2

# -------------------------------
# La calculadora NO tiene que cambiar
# porque depende del polimorfismo (cada figura tiene .area())
# -------------------------------
class CalculadoraArea:
    def calcular_area(self, figura: Figura):
        # No importa qué tipo de figura sea,
        # siempre llamo a .area()
        return figura.area()

# -------------------------------
# USO DEL CÓDIGO
# -------------------------------
calc = CalculadoraArea()

print("Área cuadrado:", calc.calcular_area(Cuadrado(4)))
print("Área círculo:", calc.calcular_area(Circulo(3)))
print("Área triángulo:", calc.calcular_area(Triangulo(6, 2)))

#Explicación dentro del código

#Clase Figura → Define un contrato (todas las figuras deben tener un método area()).

#Clases Cuadrado, Círculo, Triángulo → Cada una implementa su propio cálculo de área.
#Aquí aplicamos extensión, porque si mañana necesitas Rectángulo, solo creas otra clase.

#Clase CalculadoraArea → No se toca nunca, ya que llama al método area() sin importar qué figura reciba.
#Aquí se cumple cerrado a modificación.