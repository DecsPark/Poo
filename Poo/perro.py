# Definimos una clase llamada Perro
class Perro:
    # Metodo constructor: inicializa los artibutos pel perro
    def __init__(self, nombre, edad,caminar ):
        # Inicializamos los atributos del perro 
        self.nombre = nombre
        self.edad = edad
        self.camina = caminar
    
    # Metodos de la clase perro
    def comer(self):
        """Metodo que simula al perro comiendo."""
        print(f"{self.nombre} está comiendo su comida favorita")
    
    def ladrar(self):
        """Metodo que simula al perro ladrando."""
        print(f"{self.nombre} dice: !Guau, guau!")

    def presentarse(self):
        """Metodo que presenta al perro."""
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años")
    
    def caminar(self):
        """Metodo que dice como camina."""
        print(f"Hola , soy {self.nombre} y camino en {self.camina}")


#Creamos un objeto (instancia de la clase)
if __name__ == "__main__":
    mi_perro = Perro("Pepe", 4, "4 patas" )
    mi_perro.presentarse()
    mi_perro.comer()
    mi_perro.ladrar()
    mi_perro.caminar()