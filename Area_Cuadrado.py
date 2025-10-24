"""
Calcular el area de un cuadrado con el lado dado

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
    lado = float(input("Ingrese lado del cuadrado: "))
    return lado
    # Se ingresa el lado del cuadrado

def calcular_area(lado):
   area_cuadrado = lado * lado
   print(f"El area del cuadrado es: {area_cuadrado}")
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