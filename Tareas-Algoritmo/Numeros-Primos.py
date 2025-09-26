""""
Crear un programa el cual imprima los primeros 30 numeros primos.

Salida:
["2", "5", "7", "11", "13", "17", "19", "23", "29"]
"""
i = 1
while i <= 30:
    if i > 1:
        es_primo = True
        j = 2
        while j < i:
            if i % j == 0:
                es_primo = False
                break
            j = j + 1
        if es_primo:
            print(i)
    i = i + 2  


i = 2
while i <= 30:
   
    if i > 1:
        es_primo = True
        j = 2
        while j < i:
            if i % j == 0:
                es_primo = False
                break
            j = j + 1
        if es_primo:
            print(i)
    i = i + 2  
