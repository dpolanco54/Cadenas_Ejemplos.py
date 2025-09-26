"""
Escribir un programa que pida al usuario que introduzca una frase en la consola y una vocal, 
y después muestre por pantalla la misma frase pero con la vocal introducida en mayúscula.

Entrada: hola_mundo
Salida: hOla_mundO
"""

frase = input("Escribe una frase: ")

vocal = input("Escribe una vocal: ")

frase_modificada = frase.replace(vocal, vocal.upper())

print("Frase modificada:", frase_modificada)