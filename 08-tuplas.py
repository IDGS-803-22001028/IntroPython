'''
Las tuplas son inmutablas
se declaran con ()
'''

tupla=("uno","dos","tres")
print(tupla)

tuplasVariosDatos=(12,True,23.5,"El gato",12+4j)
print(tuplasVariosDatos)

tuplasconTuplas=(1,2,3,4,(1,2,3))
print(tuplasconTuplas)

print(tuplasVariosDatos[3])
print(tuplasVariosDatos[-2])
print(tuplasVariosDatos[0:2])
a,b,c=tupla
print(a,b,c)