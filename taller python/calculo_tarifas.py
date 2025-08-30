print("Calculos de tarifa de transporte: \n")

nombre=input("Nombre del pasajero: ")
distancia=int(input("Distancia de km: "))
estrato=int(input("Estrato del 1 al 6: ")) 
estudiante=input(" 'si' o 'no': ")

kilometro=1200*distancia

if estrato==1 or estrato==2:
    descuentro=(kilometro)*20
elif estrato==3 or estrato==4:
    descuento=(kilometro)*10
else:
    descuento=(kilometro)*0 

total_pagar=kilometro - descuento

if estudiante =="si":
    print("Descuento por estudiante aplicado")
    total_pagar=total_pagar - (total_pagar*0.05)


print("\nInformacion: ") 
print("Nombre del pasajero: ", nombre)
print("Distancia de km: ", distancia)    
print("Estrato del 1 al 6: ", estrato) 
print("Valor antes de descuento: ", kilometro)
print("Descuento", descuento)
print("Total Pagar. ", total_pagar )
