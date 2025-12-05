from persona import Persona
from estudiante import Estudiante

class Profesor(Persona): #Clase hija
    def __init__(self, nombre, apellido):
        super().__init__(nombre, apellido)
        
    def poner_nota(self, estudiante, nota):
        return estudiante.agregar_nota(nota)