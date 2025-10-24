"""
Hacer un codigo que permita convertir grados celsius a fahrenheit

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar Conversion")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion

def ingresar_datos():
    celsius = float(input("Ingrese la temperatura en grados celsius: "))
    return celsius
    # El usuario ingresa la temperatura en celsius

def calcular_conversion(celsius):
   conversion = (celsius * 9/5) +32
   print(f"La temperatura en fahrenheit es de: {conversion}")
   # Con la temperatura ingresada en celsius hacemos la conversion a fahrenheit

# Zona de codigo principal (Main)
celsius = 0
while True:
 op = mostrar_menu()
 match op:
    case 1:
        celsius = ingresar_datos()
    case 2:
        calcular_conversion(celsius)
    case 3: 
          print("Saliendo")
          break