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
    radio = float(input("Ingrese el radio del circulo: "))
    return radio
    # Se ingresa el dato de radio para poder operarlo en la funcion de calcular area

def calcular_area(radio):
   area_circulo = 3.1416 * (radio*radio)
   print(f"El area del circulo es: {area_circulo}")
   # Con el radio tomado y la formula dada calculamos el area del circulo

# Zona de codigo principal (Main)
radio = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        radio = ingresar_datos()
    case 2:
        calcular_area(radio)
    case 3: 
          print("Saliendo")
          break
