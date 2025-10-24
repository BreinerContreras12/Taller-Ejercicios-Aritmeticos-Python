"""
Determinar el volumen de un cubo con la longitud de un lado especificada

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar Volumen")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion

def ingresar_datos():
    Lado = float(input("Ingrese lado del cubo: "))
    return Lado
    # Se ingresa el lado para poder operarlo en la clase calcular volumen

def calcular_volumen(Lado):
   Volumen_cubo = Lado * Lado * Lado
   print(f"El volumen del cubo es: {Volumen_cubo}")
   # Con el lado previamente tomado se calcula el volumen del cubo y se muestra al usuario

# Zona de codigo principal (Main)
Lado = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        Lado = ingresar_datos()
    case 2:
        calcular_volumen(Lado)
    case 3: 
          print("Saliendo")
          break