class Figura:
    def __init__(self, nombre,):
        self.nombre = nombre
    
    def calcular_area(self):
        pass
    
    def calcular_perimetro(self):
        pass

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio
    
    def calcular_area(self):
        return 3.1416 * self.radio ** 2
    
    def calcular_perimetro(self):
        return 2 * 3.1416 * self.radio

class Rectangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura
    
    
    def calcular_area(self):
        return self.base * self.altura
    
    
    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, nombre, base, altura, lado1, lado2, lado3):
        super().__init__(nombre)
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
    
    def calcular_area(self):
        return (self.base * self.altura) / 2
    
    
    def calcular_perimetro(self):
        return self.lado1 + self.lado2 + self.lado3


circulo = Circulo("Círculo A", 5)
rectangulo = Rectangulo("Rectángulo B", 4, 6)
triangulo = Triangulo("Triángulo C", 3, 4, 3, 4, 5)


figuras = [circulo, rectangulo, triangulo]

area_total = 0
for figuras in figuras:
    area = Figura.calcular_area()
    print(f"Área de {Figura.nombre}: {area}")
    area_total += area

print(f"\nÁrea total de todas las figuras: {area_total}")


print("\nPerímetros de las figuras:")
for figura in figuras:
    perimetro = Figura.calcular_perimetro()  
    print(f"Perímetro de {Figura.nombre}: {perimetro}")