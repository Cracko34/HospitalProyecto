from paciente import Paciente
from medico import Medico
from problemas import Problemas

if __name__ == "__main__":
    Paciente1 = Paciente("cracko", 23)
    Paciente1.presentar_paciente()
    print("==================================================")
    Medico1 = Medico("Dr. House", 45, "mañana")
    Medico1.turnos()
    print("==================================================")
    Problema1 = Problemas("Ana", 30, "Gripe")
    Problema1.mostrar_problema()
