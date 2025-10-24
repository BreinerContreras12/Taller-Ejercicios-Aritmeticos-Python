"""
Calcular el area de un paralelogramo con base y altura dados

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
    base = float(input("Ingrese la base del paralelogramo: "))
    altura = float(input("Ingrese la altura del paralelogramo: "))
    return base,altura
    # Se ingresa la base y altura del paralelogramo

def calcular_area(base,altura):
    area_paralelogramo = base * altura
    print(f"El area del paralelogramo es: {area_paralelogramo}")
    # Con los datos previamente tomados se hace el calculo del area y se muestra al usuario

# Zona de codigo principal (Main)
base = None
altura = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        base,altura = ingresar_datos()
    case 2:
        calcular_area(base,altura)
    case 3: 
          print("Saliendo")
          break