'''
Realizar un pro que nos permita realizar las operaciones basicas 
+,-,*,/ utilizando una función para cada operación y pedir los dos 
parámetros,lo primero que se visualizara será el menú
1.-Suma,
2.- Resta,
3.-Multiplicar,
4.-Dividir,
5.-Salir
OPCION:
Luego de realizar la operación se debe mostrar el resultado y regresar al menú
'''


import os

def funcion1():
    os.system("cls")
    print("----- CALCULADORA -----")
    print("1.- Suma")
    print("2.- Resta")
    print("3.- Multiplicar")
    print("4.- Dividir")
    print("5.- Salir")

def funcion2():
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    return num1, num2

def funcion3(num1, num2):
    return num1 + num2

def funcion4(num1, num2):
    return num1 - num2

def funcion5(num1, num2):
    return num1 * num2

def funcion6(num1, num2):
    if num2 == 0:
        return "Error: no se puede dividir entre cero"
    return num1 / num2

def main():
    opcion = 0

    while opcion != 5:
        funcion1()
        opcion = int(input("OPCIÓN: "))

        if opcion >= 1 and opcion <= 4:
            a, b = funcion2()

            if opcion == 1:
                resultado = funcion3(a, b)
            elif opcion == 2:
                resultado = funcion4(a, b)
            elif opcion == 3:
                resultado = funcion5(a, b)
            elif opcion == 4:
                resultado = funcion6(a, b)

            print("Resultado:", resultado)

        elif opcion == 5:
            print("Adiós :)")
        else:
            print("Opción no válida")

        input("\nENTER para continuar")

if __name__ == "__main__":
    main()


