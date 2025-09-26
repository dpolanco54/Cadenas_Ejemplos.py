"""
Escribir un programa que pregunte por consola el precio de un producto en euros con dos decimales 
y muestre por pantalla el número de euros y el número de céntimos del precio introducido.

Entrada: 3.85
Salida:
Euros:  3
Céntimos: 85
"""

precio = input("Introduce el precio en euros (con dos decimales): ")

euros, centimos = precio.split(".")

print("Euros:", euros)
print("Céntimos:", centimos)