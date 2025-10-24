"""
Diseñar un programa que permita convertir pulgadas a centimetros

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
    Pulgadas = float(input("Ingrese la cantidad en pulgadas: "))
    return Pulgadas
    # El usuario ingresa la cantidad en pulgadas

def calcular_conversion(Pulgadas):
   centimetros = Pulgadas * 2.54
   print(f"La conversion de pulgadas a centimetros es: {centimetros}")
   # Con las pulgadas tomadas hacemos la conversion a centimetros y las mostramos al usuario

# Zona de codigo principal (Main)
Pulgadas = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        Pulgadas = ingresar_datos()
    case 2:
        calcular_conversion(Pulgadas)
    case 3: 
          print("Saliendo")
          break