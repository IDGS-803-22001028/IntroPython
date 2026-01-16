'''
Operación de multiplicación de a x b utilizando sumas
a = 3
b = 4
salida: 3+3+3+3=12
'''

x=0
a=3
b=4
resultado=0
cadena=""
while x<b:
    if x == 3:
        resultado+=a
        cadena+=str(a)+"="+str(resultado)
        x+=1
    else:           
        resultado+=a  
        cadena+=str(a)+"+"     
        x+=1

print(cadena)