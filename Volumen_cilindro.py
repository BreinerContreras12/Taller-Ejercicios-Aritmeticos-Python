"""
Determinar el volumen de un cilindro con radio de la base y altura especificados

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
    print("Datos previamente definidos en el main ")
    # El usuario no ingresa datos ya que estan definidos en el main por defecto

def calcular_volumen(radio,altura):
   Volumen_cilindro = 3.1416*((radio*radio)*altura)
   print(f"El volumen del cilindro es: {Volumen_cilindro}")
   # Con el radio y altura previamente definidos se calcula el volumen del cilindro y se muestra al usuario

# Zona de codigo principal (Main)
radio = 8
altura = 12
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