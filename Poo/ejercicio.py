class Persona:
    def __init__(self, nombre, edad):
        
        self.nombre = nombre
        self.edad = edad

    def presentar(self):
        return f"Hola, me llamo {self.nombre} y tengo {self.edad} años."

    def cumplir_años(self):
        self.edad += 1

persona1 = Persona("Ana", 20)
persona2 = Persona("Carlos", 25)


print(persona1.presentar())
print(persona2.presentar())


persona1.cumplir_años()
persona2.cumplir_años()


print(persona1.presentar())
print(persona2.presentar())