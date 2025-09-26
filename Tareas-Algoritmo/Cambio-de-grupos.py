""""
Dados como datos de entrada los nombres y el numero de grupo de estudiantes,
debe intercambiar de grupo el primer, el del medio y el ultimo 
integrante con el grupo siguiente.

["Juan", "Jose", "Fernando", "Pepe", "Pedro"]

["Fernanda", "Maria", "Rosmery", "Fabiola", "Pedro Segundo"]


Entrada              
["Juan", "Jose", "Fernando", "Pepe", "Pedro"]

["Fernanda", "Maria", "Rosmery", "Fabiola", "Pedro Segundo"]

 Salida
["Fernanda", "Jose", "Rosmery", "Pepe", "Pedro segundo"]

["Juan", "Maria", "Fernando", "Fabiola", "Pedro"]
"""

grupo1 = ["Juan", "Jose", "Fernando", "Pepe", "Pedro"]
grupo2 = ["Fernanda", "Maria", "Rosmery", "Fabiola", "Pedro Segundo"]

contador1 = 0
for estudiante in grupo1:
    contador1 = contador1 + 1

contador2 = 0
for estudiante in grupo2:
    contador2 = contador2 + 1

medio1 = contador1 // 2
medio2 = contador2 // 2

temp = grupo1[0]
grupo1[0] = grupo2[0]
grupo2[0] = temp

temp = grupo1[medio1]
grupo1[medio1] = grupo2[medio2]
grupo2[medio2] = temp

temp = grupo1[contador1 - 1]
grupo1[contador1 - 1] = grupo2[contador2 - 1]
grupo2[contador2 - 1] = temp

print("Grupo 1:", grupo1)
print("Grupo 2:", grupo2)
