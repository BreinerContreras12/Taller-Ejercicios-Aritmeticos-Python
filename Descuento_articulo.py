"""
Diseñar un programa que pida el precio de un articulo y calcule el 10% de descuento

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar descuento")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    precio = float(input("Ingrese el precio del articulo: "))
    return precio
    # Se ingresa el dato de precio para poder operarlo en la funcion de calcular descuento

def calcular_descuento(precio):
   descuento = precio * 0.10
   print(f"El 10% de descuento es: {descuento}")
   # Con el precio tomado y la formula dada calculamos el descuento

# Zona de codigo principal (Main)
precio = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        precio = ingresar_datos()
    case 2:
        calcular_descuento(precio)
    case 3: 
          print("Saliendo")
          break