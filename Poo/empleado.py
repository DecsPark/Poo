class Empleado:
    
    def __init__(self, nombre, salario):
        self.__nombre = nombre
        self.__salario = salario   

   
    def get_salario(self):
        return self.__salario

    def aumentar_salario(self, porcentaje):
        if porcentaje > 0:
            aumento = self.__salario * (porcentaje / 10)
            self.__salario += aumento
            return aumento
        return 0


    def mostrar_info(self):
        return f"Empleado: {self.__nombre} - Salario: ${self.__salario}"


if __name__ == "__main__":
    empleado = Empleado("Carlos Ruiz", 2000)
    print(empleado.mostrar_info())

    aumento = empleado.aumentar_salario(10)
    print("Salario actualizado después del aumento:")
    print(empleado.mostrar_info())
    print(f"Incremento aplicado: ${aumento}")