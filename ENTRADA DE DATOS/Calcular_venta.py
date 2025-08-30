
print("💰💶Calcular venta de producto💶💰")

producto=input("nombre del producto: ")
cantidad=int(input("Ingrese cantidad: "))
precio=float(input("Ingrese precio: "))

#se crea una variable para 
subtotal=cantidad*precio
iva=subtotal*0.19
total=subtotal+iva 

#Mostrar info
print(f"producto comprado: {producto}")
print(f"cantidad: {cantidad}")
print(f"precio: {precio:,}")
print(f"subtotal: {subtotal:,.0f}")
print(f"iva (19%): {iva:,}")
print(f"total: {total:,}")
print("\nGracias por su compra! 🛍️") 