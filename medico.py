from persona import Persona

class Medico(Persona):
    def __init__(self, nombre, edad, turno):
        super().__init__(nombre, edad)
        self.turno = turno

    def turnos(self):
        if self.turno in ["mañana", "tarde", "noche"]:
            print(f"El médico {self.nombre} tiene turno {self.turno}")
        else:
            print(f"El médico {self.nombre} no tiene un turno válido")

    def asignar_turno(self, nuevo_turno):
        if nuevo_turno in ["mañana", "tarde", "noche"]:
            self.turno = nuevo_turno
            print(f"Turno actualizado a: {self.turno}")
        else:
            print("Turno inválido.")
