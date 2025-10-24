"""
Diseñar un programa que pida un numero y calcule la raiz cuadrada utilizando operadores aritmeticos

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar Raiz")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    num = float(input("Ingrese un numero: "))
    return num
    # Se ingresa el numero a operar en la funcion mostrar raiz

def Mostrar_raiz(num):
   raiz = num **0.5
   print(f"La raiz cuadrada de {num} es: {raiz}")
   # Con el numero previamente tomado se calcula la raiz cuadrada y se muestra al usuario
   
# Zona de codigo principal (Main)
num = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        num = ingresar_datos()
    case 2:
        Mostrar_raiz(num)
    case 3: 
          print("Saliendo")
          break