from estudiante import Estudiante
from profesor import Profesor
from persona import Persona

profesor1 = Profesor("Bairon", "Agudelo")

Estudiante1 = Estudiante("Matias", "Quintero")
Estudiante2 = Estudiante("Juliana", "Bustamante")

profesor1.poner_nota(Estudiante1, 4.3)
profesor1.poner_nota(Estudiante2, 3.5)

Estudiante1.calcular_promedio()
Estudiante2.calcular_promedio()

print(Estudiante1.mostrar_info())
print(Estudiante2.mostrar_info())


def menu():
    while True:
        print("mostar info")
        print("1. Mostrar info de Matias Quintero")
        print("2. Mostrar info de Juliana Bustamante")
        print("3. Mostrar info de todos los estudiantes")
        print("0. Salir")
        opcion = input("Seleccione la opcion que desee: ")

        if opcion == "1":
            print("estado del estudiante")
            print(Estudiante1.mostrar_info())

        elif opcion == "2":
            print("estado del estudiante")
            print(Estudiante2.mostrar_info())

        elif opcion == "3":
            print("estado del estudiante")
            print(Estudiante1.mostrar_info())
            print(Estudiante2.mostrar_info())

        elif opcion == "0":
            print("Saliendo del programa....")
            break

        else:
            print("opción no valida. intente nuevamente.")


menu()