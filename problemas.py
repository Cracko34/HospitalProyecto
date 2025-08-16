from paciente import Paciente

class Problemas(Paciente):
    def __init__(self, nombre, edad, problema):
        super().__init__(nombre, edad)
        self.__problema = problema

    def mostrar_problema(self):
        print(f"Paciente: {self.nombre}\nEdad: {self.obtener_edad()}\nProblema: {self.__problema}")

    def obtener_problema(self):
        return self.__problema
