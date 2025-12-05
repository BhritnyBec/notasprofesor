from persona import Persona

class Estudiante(Persona): #clase hija
     def __init__(self, nombre, apellido):
        super().__init__(nombre, apellido)
        self.notas = []
        self.promedio = 0
        self.estado = "Sin calificar"
        
     def agregar_nota(self, nota):
        self.notas.append(nota)
         
     def calcular_promedio(self):
        if len(self.notas) > 0:
            self.promedio = sum(self.notas) / len(self.notas)
            self.estado = "APROBADO" if self.promedio >= 3.0 else "REPROBADO"
   
     def mostrar_info(self):
          return f"{self.nombre} {self.apellido} Proedio: {self.promedio:.2f} Estado: {self.estado}"