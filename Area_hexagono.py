"""
Calcular el area de un hexagono regular con su lado dado

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar area")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    lado = float(input("Ingrese lado del hexagono: "))
    return lado
    # Se ingresa el lado del hexagono

def calcular_area(lado):
   area_hexagono = (3*(3**0.5) / 2 ) * lado * lado
   print(f"El area del hexagono es: {area_hexagono}")
   # Con el lado previamente tomado se hace el calculo del area y se muestra al usuario

# Zona de codigo principal (Main)
lado = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        lado = ingresar_datos()
    case 2:
        calcular_area(lado)
    case 3: 
          print("Saliendo")
          break