"""
Escribir un programa que pregunte el nombre del usuario en la consola y un número entero 
e imprima por pantalla en líneas distintas el nombre del usuario tantas veces como el número introducido

Entrda: Diego, 3
Salida:
Diego
Diego
Diego 
"""
nombre = input("Escribe tu nombre: ")

numero = int(input("Escribe un número entero: "))

for i in range(numero):
    print(nombre)