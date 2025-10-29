class Gato:
    def __init__(self, nombre, edad):

        self.nombre = nombre
        self.edad = edad

    def comer(self):
        """Metodo que simula al gato comiendo"""
        print(f"{self.nombre} esta comiendo su cuido")

    def saltar(self):
        """Metodo que simula al gato saltar"""
        print(f"{self.nombre} le encanta saltar por todo lado")

    def maullar(self):
        """Metodo que simula al gato maullar"""
        print(f"{self.nombre} dice: !Miau, Miau!")

if __name__ == "__main__":
    mi_gato = Gato("Monchi", 2)
    mi_gato.comer()
    mi_gato.saltar()
    mi_gato.maullar()