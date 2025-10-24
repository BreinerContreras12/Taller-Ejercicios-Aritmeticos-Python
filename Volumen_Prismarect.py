"""
Determinar el volumen de un prisma rectangular con longitud ancho y altura especificados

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
    largo = float(input("Ingrese el largo del prisma: "))
    ancho = float(input("Ahora ingrese el ancho: "))
    altura = float(input("Por ultimo la altura del prisma: "))
    return largo,ancho,altura
    # El usuario ingresa los datos necesarios para calcular el area

def calcular_volumen(largo,ancho,altura):
   Volumen_Prisma = largo * ancho * altura
   print(f"El volumen del prisma es: {Volumen_Prisma}")
   # Con los datos previamente tomados se calcula el volumen del prisma y se muestra al usuario

# Zona de codigo principal (Main)
largo = None
ancho = None
altura = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        largo,ancho,altura = ingresar_datos()
    case 2:
        calcular_volumen(largo,ancho,altura)
    case 3: 
          print("Saliendo")
          break