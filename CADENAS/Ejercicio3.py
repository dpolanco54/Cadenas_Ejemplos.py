"""
Escribir un programa que pregunte el nombre del usuario en la consola y después de que el usuario lo introduzca 
muestre por pantalla <NOMBRE> tiene <n> letras, donde <NOMBRE> es el nombre de usuario en mayúsculas y <n> es el número 
de letras que tienen el nombre.

Entrada: Diego
Salida: DIEGO tiene 5 letras
"""

nombre = input("Escribe tu nombre: ")

num_letras = len(nombre.replace(" ", ""))

print(nombre.upper(), "tiene", num_letras, "letras")