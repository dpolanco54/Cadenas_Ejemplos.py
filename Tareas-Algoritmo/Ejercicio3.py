""""
Crear un programa en Python el cual recibe una lista ordenado de valores enteros y devuelve como salida una lista de valores sin repeticiones

Entrada:
["1", "2", "3", "4", "5", "2", "1", "3"]
Salida:
["1", "2", "3", "4", "5"]
"""
lista = []

print("Ingresa números enteros (para terminar escribe -1):")

while True:
    num = int(input("Número: "))
    if num == -1:
        break
    lista.append(num)

lista_sin_repetidos = []

for n in lista:
    if n not in lista_sin_repetidos:
        lista_sin_repetidos.append(n)

print("Lista original:", lista)
print("Lista sin repeticiones:", lista_sin_repetidos)
