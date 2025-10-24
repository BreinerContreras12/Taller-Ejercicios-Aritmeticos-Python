"""
Diseñar un programa que pida la cantidad de dinero en una cuenta y que calcule el 5% de interes

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar interes")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    dinero = float(input("Ingrese el dinero que hay en la cuenta: "))
    return dinero
    # Se ingresa el dinero de la cuenta para poder operarlo en la funcion de calcular interes

def calcular_interes(dinero):
   interes = dinero * 0.05
   print(f"El 5% de interes es: {interes}")
   # Con el dinero de la cuenta tomado y la formula dada calculamos el interes

# Zona de codigo principal (Main)
dinero = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        dinero = ingresar_datos()
    case 2:
        calcular_interes(dinero)
    case 3: 
          print("Saliendo")
          break