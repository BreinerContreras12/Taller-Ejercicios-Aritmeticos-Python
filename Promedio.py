"""
Diseñar un programa que pida dos numeros y calcule el promedio de ambos

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar promedio")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    n1 = float(input("Ingrese un numero: "))
    n2 = float(input("Ingrese otro: "))
    return n1,n2
    # Se ingresan los dos numeros para poder operarlos en la funcion de mostrar promedio

def Mostrar_promedio(n1,n2):
   promedio = n1 + n2 / 2
   print(f"El promedio de los dos numeros es: {promedio}")
   # Con los dos numeros previamente tomados se calcula el promedio y se muestra al usuario
   
# Zona de codigo principal (Main)
n1 = None
n2 = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        n1,n2 = ingresar_datos()
    case 2:
        Mostrar_promedio(n1,n2)
    case 3: 
          print("Saliendo")
          break