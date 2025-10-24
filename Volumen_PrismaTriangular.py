"""
Determinar el volumen de un prisma triangular con la longitud de la base, altura y ancho especificados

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
    base_tri = float(input("Ingrese la base del triangulo: "))
    altura_tri = float(input("Ahora ingrese al altura del triangulo: "))
    altura_prisma = float(input("Por ultimo la altura del prisma: "))
    return base_tri,altura_tri,altura_prisma
    # El usuario ingresa los datos necesarios para calcular el area del prisma triangular

def calcular_volumen(base_tri,altura_tri,altura_prisma):
   Volumen_Prisma = ((base_tri*altura_tri) / 2) * altura_prisma
   print(f"El volumen del prisma es: {Volumen_Prisma}")
   # Con los datos previamente tomados se calcula el volumen del prisma y se muestra al usuario

# Zona de codigo principal (Main)
base_tri = None
altura_tri = None
altura_prisma = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        base_tri,altura_tri,altura_prisma = ingresar_datos()
    case 2:
        calcular_volumen(base_tri,altura_tri,altura_prisma)
    case 3: 
          print("Saliendo")
          break
