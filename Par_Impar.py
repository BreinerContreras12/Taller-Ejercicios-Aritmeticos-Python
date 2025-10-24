"""
Diseñar un programa que pida un numero y determine si es par o impar usando el operador de modulo %

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar si es par o impar")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    num = float(input("Ingrese un numero: "))
    return num
    # Se ingresa el numero para poder operarlo en la funcion de mostrar par o impar

def Mostrar_par_impar(num):
   if num % 2 == 0: print("El numero es par")
   else: print("El numero es impar")
   # Con el numero previamente tomado se calcula que el residuo de la division sea 0
   
# Zona de codigo principal (Main)
num = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        num = ingresar_datos()
    case 2:
        Mostrar_par_impar(num)
    case 3: 
          print("Saliendo")
          break