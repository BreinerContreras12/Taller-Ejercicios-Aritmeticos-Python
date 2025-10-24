"""
Diseñar un programa que pida dos numeros enteros y muestre el cociente de la division entera

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar cociente")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    n1 = int(input("Ingrese un numero entero : "))
    n2 = int(input("Ingrese otro: "))
    return n1,n2
    # Se ingresan los dos numeros para poder operarlos en la funcion de mostrar cociente

def Mostrar_cociente(n1,n2):
   cociente = n1 // n2
   print(f"El cociente de la division de los dos numeros es: {cociente}")
   # Con los dos numeros previamente tomados se calcula el cociente y se muestra al usuario
   
# Zona de codigo principal (Main)
n1 = None
n2 = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        n1,n2 = ingresar_datos()
    case 2:
        Mostrar_cociente(n1,n2)
    case 3: 
          print("Saliendo")
          break
