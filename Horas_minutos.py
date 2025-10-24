"""
Diseñar un programa que pida un numero en horas y lo convierta a minutos utilizando operadores aritmeticos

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
    horas = float(input("Ingrese el numero de horas: "))
    return horas
    # El usuario ingresa el numero de horas

def calcular_conversion(horas):
   minutos = horas * 60
   print(f"La conversion a minutos es: {minutos}")
   # Con las horas tomados hacemos la conversion a minutos y las mostramos al usuario

# Zona de codigo principal (Main)
horas = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        horas = ingresar_datos()
    case 2:
        calcular_conversion(horas)
    case 3: 
          print("Saliendo")
          break