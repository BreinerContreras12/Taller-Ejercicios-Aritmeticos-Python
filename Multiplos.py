"""
Diseñar un programa que determine si un numero es multiplo de otro ingresado por el usuario

"""

# Zona de construccion de funciones
def mostrar_menu():

    print("Ingrese la opcion que desee: ")
    print("1. Ingresar datos")
    print("2. Mostrar si es multiplo")
    print("3. Salir")
    op = int(input("Opcion: "))
    return op
    # Se ingresan las opciones que se deseen ejecutar por cada vuelta y retornar el valor de op = opcion
    
def ingresar_datos():
    num = int(input("Ingrese un numero: "))
    num2 = int(input("Ingrese otro: "))
    return num,num2
    # Se ingresa los dos numeros para poder operarlos en la funcion de mostrar multiplo

def Mostrar_multiplo(num,num2):
   if num % num2 == 0:
      print(f"{num} es multiplo de {num2}")
   else: print(f"{num} no es multiplo ")
   # Con los numeros previamente tomados se calcula si es multiplo el primero del segundo o no
   
# Zona de codigo principal (Main)
num = None
num2 = None
while True:
 op = mostrar_menu()
 match op:
    case 1:
        num,num2 = ingresar_datos()
    case 2:
        Mostrar_multiplo(num,num2)
    case 3: 
          print("Saliendo")
          break
