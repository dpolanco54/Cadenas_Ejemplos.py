"""
Escribir un programa que pida al usuario que introduzca una frase en la consola y muestre por pantalla la frase invertida.

Entrada: Hola
Salida: aloH
"""

frase = input("Escribe una frase: ")

frase_invertida = frase[::-1]

print("La frase invertida es:", frase_invertida)