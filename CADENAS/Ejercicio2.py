"""
Escribir un programa que pregunte el nombre completo del usuario en la consola y después muestre por pantalla 
el nombre completo del usuario tres veces, una con todas las letras minúsculas, otra con todas las letras mayúsculas 
y otra solo con la primera letra del nombre y de los apellidos en mayúscula. El usuario puede introducir su nombre combinando 
mayúsculas y minúsculas como quiera.

Entrada: Diego Ricardo Polanco Valdés
Salida: 
diego ricardo polanco valdés
DIEGO RICARDO POLANCO VALDÉS
Diego Ricardo Polanco Valdés
"""
nombre_completo = input("Escribe tu nombre completo: ")

print(nombre_completo.lower())

print(nombre_completo.upper())

print(nombre_completo.title())