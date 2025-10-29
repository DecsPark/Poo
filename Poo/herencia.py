# Class base: Animal
class Animal:
    # Método constructor: define los atributos comunes
    def __init__(self, nombre,edad):
        self.nombre = nombre
        self.edad = edad

    # Método común para presentar al animal
    def presentar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.") 

# Subclase: Perro (hereda de Animal)
class Perro(Animal):
    def __init__(self, nombre, edad):
        # Llama al constructor de la clase padre (Animal)
        super().__init__(nombre, edad)

    # Método propio del perro
    def comer(self):
        print(f"{self.nombre} está comiendo su comida favorita.")

# Subclase: Gato (hereda de Animal)
class Gato(Animal):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    # Método propio del gato
    def caminar(self):
        print(f"{self.nombre} está caminando silenciosamente.")

# Creación de los objetos (instructas)
perro = Perro("Pancho", 4)
gato = Gato("Paco", 3)

# Uso de los métodos
perro.presentar()   # Método heredado de Animal
perro.comer()   # Método propio de Perro

gato.presentar()    # Método heredado de Animal
gato.caminar()  # Método propio de Gato