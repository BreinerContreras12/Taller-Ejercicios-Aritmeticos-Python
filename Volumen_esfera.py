"""
Determinar el volumen de una esfera con su radio dado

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
    radio = float(input("Ingrese radio de la esfera: "))
    return radio

def calcular_volumen(radio):
   Volumen_esfera = (4/3)* 3.1416*(radio*radio*radio)
   print(f"El volumen de la esfera es: {Volumen_esfera}")
   # Con el radio previamente tomado se calcula el volumen de la esfera y se muestra al usuario

# Zona de codigo principal (Main)
radio = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        radio = ingresar_datos()
    case 2:
        calcular_volumen(radio)
    case 3: 
          print("Saliendo")
          break