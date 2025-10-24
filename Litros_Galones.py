"""
Diseñar un programa que permita convertir litros a galones

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar conversion")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion

def ingresar_datos():
    Litros = float(input("Ingrese una cantidad en litros: "))
    return Litros
    # El usuario ingresa la cantidad en litros

def calcular_conversion(Litros):
   Galones = Litros * 0.264172
   print(f"La conversion de litros a galones es: {Galones}")
   # Con los litros tomados hacemos la conversion a galones y las mostramos al usuario

# Zona de codigo principal (Main)
Litros = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        Litros = ingresar_datos()
    case 2:
        calcular_conversion(Litros)
    case 3: 
          print("Saliendo")
          break