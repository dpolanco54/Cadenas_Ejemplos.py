acumulado = 0
for actual in range(0, 10):
    print("Ingrese la nota")
    nota_actual = float(input())
    acumulado = acumulado + nota_actual
    #aca continua cuando hace las 10 repeticiones 
    print(f"El promedio es {acumulado/10}")