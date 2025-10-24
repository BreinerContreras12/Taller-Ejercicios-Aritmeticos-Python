"""
Determinar el volumen de un cono con radio de la base y altura especificados

"""

def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar Volumen")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion

def ingresar_datos():
    print("Datos previamente definidos en el main ")
    # El usuario no ingresa datos ya que estan definidos en el main por defecto

def calcular_volumen(radio,altura):
   Volumen_cono = (1/3) * 3.1416*((radio*radio)*altura)
   print(f"El volumen del cono es: {Volumen_cono}")
   # Con el radio y altura previamente definidos se calcula el volumen del cono y se muestra al usuario

# Zona de codigo principal (Main)
radio = 15
altura = 7
while True:
 op = mostrar_menu()
 match op:
    case 1:
        ingresar_datos()
    case 2:
        calcular_volumen(radio,altura)
    case 3: 
          print("Saliendo")
          break