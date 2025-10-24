"""
Convertir dolares a euros utilizando una tasa de cambio dada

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
    dolares = float(input("Ingrese la cantidad en dolares: "))
    return dolares
    # El usuario ingresa la cantidad a comvertir en dolares

def calcular_conversion(dolares):
   euros = dolares * tasa_cambio
   print(f"La conversion a euros es de: {euros}")
   # Con la cantidad ingresada en dolares hacemos la conversion a euros segun la comversion dada

# Zona de codigo principal (Main)
dolares = 0
tasa_cambio = 0.86
while True:
 op = mostrar_menu()
 match op:
    case 1:
        dolares = ingresar_datos()
    case 2:
        calcular_conversion(dolares)
    case 3: 
          print("Saliendo")
          break