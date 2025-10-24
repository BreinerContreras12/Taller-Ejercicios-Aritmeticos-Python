"""
Diseñar un programa que pida el radio de un circulo y permita calcular la circunferencia

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar Circunferencia")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    radio = float(input("Ingrese el radio del circulo: "))
    return radio
    # Se ingresa el dato de radio para poder operarlo en la funcion de calcular circunferencia

def calcular_circunferencia(radio):
   circunferencia = (2 * 3.1416) * radio
   print(f"La circunferencia del circulo de radio {radio} es: {circunferencia}")
   # Con el radio tomado y la formula dada calculamos la circunferencia

# Zona de codigo principal (Main)
circunferencia = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        circunferencia = ingresar_datos()
    case 2:
        calcular_circunferencia(circunferencia)
    case 3: 
          print("Saliendo")
          break