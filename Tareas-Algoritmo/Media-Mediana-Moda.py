""""
Crear un programa que dadas las notas de un grupo de estudiantes calcule:

La media aritmetica
La mediana
La moda
Entrada:
[50, 70, 90, 75, 70]
Salida:
Media aritmética: 71.0
Mediana: 70.0
Moda: 70.0
"""
entrada = input("Ingresa las notas separadas por espacios: ")
notas = list(map(float, entrada.split()))

media = sum(notas) / len(notas)

notas.sort()
n = len(notas)

if n % 2 == 0:
    mediana = (notas[n//2 - 1] + notas[n//2]) / 2
else:
    mediana = notas[n//2]

moda = None
max_repeticiones = 0

for nota in notas:
    repeticiones = notas.count(nota)
    if repeticiones > max_repeticiones:
        max_repeticiones = repeticiones
        moda = nota

print("Media aritmética:", media)
print("Mediana:", mediana)
print("Moda:", moda)
