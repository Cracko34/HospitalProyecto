from persona import Persona

class Paciente(Persona):
    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)
    
    def presentar_paciente(self):
        print(f"Paciente: {self.nombre}\nEdad: {self.obtener_edad()}")
