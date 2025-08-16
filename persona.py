class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.__edad = None
        self.setear_edad(edad)

    def obtener_edad(self):
        return self.__edad
    
    def setear_edad(self, nueva_edad):
        if nueva_edad >= 0:
            self.__edad = nueva_edad
        else:
            print("[ERROR]: La edad debe ser mayor o igual a 0")
