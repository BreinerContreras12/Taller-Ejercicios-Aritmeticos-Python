"""
Desarrolle un programa que permita calcular el residuo de la division entre dos numeros ingresados por el usuario

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar residuo")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    n1 = float(input("Ingrese un numero: "))
    n2 = float(input("Ingrese otro: "))
    return n1,n2
    # Se ingresan los dos numeros para poder operarlos en la funcion de mostrar residuo

def Mostrar_residuo(n1,n2):
   residuo = n1 % n2
   print(f"El residuo de la division de los dos numeros es: {residuo}")
   # Con los dos numeros previamente tomados se calcula el residuo de la division y se muestra al usuario
   
# Zona de codigo principal (Main)
n1 = None
n2 = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        n1,n2 = ingresar_datos()
    case 2:
        Mostrar_residuo(n1,n2)
    case 3: 
          print("Saliendo")
          break