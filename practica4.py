'''
Pedir al usaurio que ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pares e impares
[5.3,2,8,5,3,2,1,4,7,9,6,5,3,2,1,0,4,6,8,9]
5-2(5 se repite 2 veces)
2-3(2 se repite 3 veces)
3-3(3 se repite 3 veces)
pares:[2,8,4,6]
impares:[5,3,1,7,9]
'''

numeros = []

for i in range(20):
    num = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(num)

numeros.sort()
print("\nLista ordenada:")
print(numeros)


conteo = []
revisados = []

for n in numeros:
    if n not in revisados:
        conteo.append([n, numeros.count(n)])
        revisados.append(n)

conteo.sort(key=lambda x: x[1], reverse=True)

# Mostrar solo los 3 más repetidos
print("\nLos 3 números más repetidos:")
for i in range(3):
    if conteo[i][1] > 1:
        print(f"{conteo[i][0]} - {conteo[i][1]} veces")

pares = []
impares = []

for n in numeros:
    if n % 2 == 0 and n not in pares:
        pares.append(n)
    elif n % 2 != 0 and n not in impares:
        impares.append(n)

print("\nPares:")
print(pares)

print("\nImpares:")
print(impares)



