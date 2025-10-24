"""
Determinar el volumen de una piramide con longitud de la base, ancho y altura especificados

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
    largo = float(input("Ingrese el largo de la piramide: "))
    ancho = float(input("Ahora ingrese el ancho: "))
    altura = float(input("Por ultimo la altura: "))
    return largo, ancho, altura
    # Se ingresan los datos de largo,ancho y altura de la piramide

def calcular_volumen(largo,ancho,altura):
   base = largo * ancho
   Volumen_piramide = (base * altura) / 3
   print(f"El volumen de la esfera es: {Volumen_piramide}")
   # Con los datos previamente tomados se calcula el volumen de la piramide y se muestra al usuario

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