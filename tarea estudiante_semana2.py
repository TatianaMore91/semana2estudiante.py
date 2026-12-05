
class Estudiante:

    
    def __init__(self,nombre, edad,curso):

        self.nombre = nombre
        self.edad = edad
        self.curso = curso

    
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Curso:", self.curso)

    
    def estudiar(self):
        print(self.nombre, "está estudiando.")

estudiante1 = Estudiante("Maira", 15,"Primero BGU")
estudiante2 = Estudiante("Carlos", 16, "Segundo BGU")

print("DATOS DEL PRIMER ESTUDIANTE")
estudiante1.mostrar_datos()
estudiante1.estudiar()

print("\nDATOS DEL SEGUNDO ESTUDIANTE")
estudiante2.mostrar_datos()
estudiante2.estudiar()