print("Sistema de evalucacion de Notas: \n")

nombre=input("Nombre del estudiante: ") 
documento=int(input("Documento de identidad: "))
grado=int(input("Grado: "))
edad=int(input("Edad: "))

nota1=float(input("Ingrese su primera nota: ")) 
nota2=float(input("Ingrese su segunda nota: "))
nota_examen=float(input("Ingrese su nota del examen: "))

promedio=(nota1*0.30)+(nota2*0.30)+(nota_examen*0.40) 

print("\nInformacion: ")

print("nombre del estudiante:", nombre)
print("documento: ", documento) 
print("Grado: ", grado) 
print("Su edad: ", edad) 
print("promedio: ", promedio)

if promedio<3.49 and promedio>3.0:
    print("desempeño basico: ") 
elif promedio<4.49 and promedio>3.5:    
    print("Buen desempeño: ")
elif promedio<5.0 and promedio>4.5:
    print("Excelente desempeño: ") 
else:
    print("Reprobado: ")         

