"""
Calcular el area de un trapecio con sus longitudes de bases y altura especificadas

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
    base_menor = float(input("Ingrese la base menor del trapecio: "))
    base_mayor = float(input("Ingrese la base mayor del trapecio: "))
    altura = float(input("Ingrese la altura del trapecio: "))
    return base_menor,base_mayor,altura
    # Se ingresa los datos para poder operarlos en la funcion de calcular area

def calcular_area(base_menor,base_mayor,altura):
   area_trapecio = ((base_mayor + base_menor) * altura) / 2
   print(f"El area del trapecio es: {area_trapecio}")
   # Con los datos previamente tomados calculamos el area del trapecio

# Zona de codigo principal (Main)
base_mayor = None
base_menor = None
altura = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        base_menor,base_mayor,altura = ingresar_datos()
    case 2:
        calcular_area(base_menor,base_mayor,altura)
    case 3: 
          print("Saliendo")
          break
