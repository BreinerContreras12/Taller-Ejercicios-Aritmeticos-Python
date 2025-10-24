"""
Generar un codigo que convierta kilometros a millas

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
    kilometros = float(input("Ingrese la distancia en kilometros: "))
    return kilometros
    # El usuario ingresa la cantidad en kilometros

def calcular_conversion(kilometros):
   millas = kilometros * 0.621371
   print(f"La conversion de kilometros a millas es: {millas}")
   # Con los kilometros tomados hacemos la conversion a millas y las mostramos al usuario

# Zona de codigo principal (Main)
kilometros = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        kilometros = ingresar_datos()
    case 2:
        calcular_conversion(kilometros)
    case 3: 
          print("Saliendo")
          break