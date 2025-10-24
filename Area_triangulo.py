"""
Calcular el area de un triangulo con base y alturas dadas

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
    base = float(input("Ingrese base del triangulo: "))
    altura = float(input("Ingrese altura del triangulo: "))
    return base, altura
    # Se ingresan los datos de base y altura para poder operarlos en la funcion de calcular area

def calcular_area(base,altura):
   area_triangulo = (base * altura)/2
   print(f"El area del triangulo es {area_triangulo}")
   # Con la base  y altura previamente tomadas se calcula el area del triangulo y se muestra al usuario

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
