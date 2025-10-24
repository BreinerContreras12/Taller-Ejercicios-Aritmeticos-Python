"""
Diseñar un programa que permita convertir libras a kilogramos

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
    Libras = float(input("Ingrese una cantidad en libras: "))
    return Libras
    # El usuario ingresa la cantidad en libras

def calcular_conversion(Libras):
   Kilogramos = Libras * 0.453592
   print(f"La conversion de libras a kilogramos es: {Kilogramos}")
   # Con las libras tomadas hacemos la conversion a kilos y las mostramos al usuario

# Zona de codigo principal (Main)
Libras = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        Libras = ingresar_datos()
    case 2:
        calcular_conversion(Libras)
    case 3: 
          print("Saliendo")
          break