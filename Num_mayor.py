"""
Diseñar un programa que pida dos numeros y muestre el mayor de los dos utilizando operadores aritmeticos

"""
# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar numero mayor")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    num = int(input("Ingrese un numero: "))
    num2 = int(input("Ingrese otro: "))
    return num,num2
    # Se ingresa los dos numeros para poder operarlos en la funcion de mostrar mayor

def Mostrar_mayor(num,num2):
   mayor = (num + num2 + abs(num - num2)) / 2
   print(f"El numero mayor de los dos es: {mayor}")
   # Con los numeros previamente tomados se calcula cual de los dos es el mayor
   
# Zona de codigo principal (Main)
num = None
num2 = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        num,num2 = ingresar_datos()
    case 2:
        Mostrar_mayor(num,num2)
    case 3: 
          print("Saliendo")
          break