"""
Calcular el area de un rectangulo con base y anchos dados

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
    base = float(input("Ingrese base del rectangulo: "))
    anchura = float(input("Ingrese ancho del rectangulo: "))
    return base, anchura
    # Se ingresan los datos de base y anchura para poder operarlos en la funcion de calcular area

def calcular_area(base,anchura):
   area_rectangulo = base * anchura
   print(f"El area del triangulo es {area_rectangulo}")
   # Con la base y anchura previamente tomadas se calcula el area del rectangulo y se muestra al usuario

# Zona de codigo principal (Main)
base = None
anchura = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        base,anchura = ingresar_datos()
    case 2:
        calcular_area(base,anchura)
    case 3: 
          print("Saliendo")
          break
