'''
Pedir un numero al usuario
mostrar la tabla de multiplicar del numero
'''

numero = int(input("Ingrese un número: "))

print(f"\nTabla de multiplicar del {numero}")

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)
